import math

from PySide6.QtCore import Qt
from PySide6.QtGui import QKeySequence, QShortcut
from PySide6.QtWidgets import (
    QMainWindow, QWidget, QLabel, QLineEdit, QPushButton, QListWidget,
    QGridLayout, QVBoxLayout, QHBoxLayout, QFrame
)

from calculator.engine import CalculatorEngine, CalculationError
from calculator.history import CalculationHistory
from ui.buttons import make_button
from ui.styles import APP_STYLE


class CalculatorWindow(QMainWindow):

    def __init__(self):
        super().__init__()

        # Backend objects: expression evaluator + in-memory history
        self.engine = CalculatorEngine()
        self.history = CalculationHistory()

        # Window widths used by the expand/collapse animation-ish behavior
        self._collapsed_width = 900
        self._expanded_width = 1200

        self.setWindowTitle("Scientific Calculator")
        self.setMinimumSize(760, 650)
        self.resize(self._collapsed_width, 720)
        self.setStyleSheet(APP_STYLE)  # apply global QSS

        self._build_ui()
        self._connect_shortcuts()

    # =========================================================
    # UI construction
    # =========================================================

    def _build_ui(self):
        central = QWidget()
        self.setCentralWidget(central)

        # Top-level horizontal layout:
        #   [scientific panel] [toggle btn] [calculator] [history]
        outer = QHBoxLayout(central)
        outer.setContentsMargins(18, 20, 18, 20)
        outer.setSpacing(12)

        # -------------------------------------------------
        # Expand / collapse button
        # -------------------------------------------------

        self.toggle_button = make_button(
            "<<",
            "toggle",
            "Open scientific functions"
        )
        self.toggle_button.setFixedWidth(34)
        self.toggle_button.clicked.connect(self._toggle_scientific)

        # -------------------------------------------------
        # Standard calculator
        # -------------------------------------------------

        calculator = QWidget()
        calculator.setMinimumWidth(330)

        main = QVBoxLayout(calculator)
        main.setContentsMargins(0, 0, 0, 0)
        main.setSpacing(13)

        # Header row: title + angle-mode toggle
        header = QHBoxLayout()

        brand = QLabel("CALCULATOR")
        brand.setObjectName("brand")

        header.addWidget(brand)
        header.addStretch()

        self.mode_button = make_button(
            "DEG",
            "mode",
            "Switch between degrees and radians"
        )
        self.mode_button.setFixedWidth(76)
        self.mode_button.clicked.connect(self._toggle_angle_mode)

        header.addWidget(self.mode_button)
        main.addLayout(header)

        # Display area: expression input on top, result below
        display = QFrame()
        display.setObjectName("display")

        display_layout = QVBoxLayout(display)
        display_layout.setContentsMargins(16, 12, 16, 12)
        display_layout.setSpacing(7)

        self.expression = QLineEdit()
        self.expression.setPlaceholderText("Enter an expression...")
        self.expression.setFrame(False)
        self.expression.setAlignment(Qt.AlignRight)
        # Pressing Enter inside the input triggers calculation
        self.expression.returnPressed.connect(self._calculate)

        self.result = QLabel("0")
        self.result.setObjectName("result")
        self.result.setAlignment(Qt.AlignRight | Qt.AlignVCenter)

        display_layout.addWidget(self.expression)
        display_layout.addWidget(self.result)

        main.addWidget(display)

        # Standard keypad — 4x4 grid of (label, role) pairs
        grid = QGridLayout()
        grid.setSpacing(9)

        standard_keys = [
            [("AC", "utility"), ("±", "utility"),
             ("%", "operator"), ("÷", "operator")],

            [("7", "number"), ("8", "number"),
             ("9", "number"), ("×", "operator")],

            [("4", "number"), ("5", "number"),
             ("6", "number"), ("−", "operator")],

            [("1", "number"), ("2", "number"),
             ("3", "number"), ("+", "operator")],
        ]

        for r, row in enumerate(standard_keys):
            for c, (label, role) in enumerate(row):
                button = make_button(label, role)
                # default-arg trick captures 'label' per iteration
                # (otherwise lambda would close over the final value)
                button.clicked.connect(
                    lambda checked=False, value=label:
                    self._button_pressed(value)
                )
                grid.addWidget(button, r, c)

        # Bottom row: "0" spans two columns
        zero_button = make_button("0", "number")
        zero_button.clicked.connect(
            lambda checked=False: self._button_pressed("0")
        )
        grid.addWidget(zero_button, 4, 0, 1, 2)

        decimal_button = make_button(".", "number")
        decimal_button.clicked.connect(
            lambda checked=False: self._button_pressed(".")
        )
        grid.addWidget(decimal_button, 4, 2)

        equals_button = make_button("=", "equals")
        equals_button.clicked.connect(
            lambda checked=False: self._button_pressed("=")
        )
        grid.addWidget(equals_button, 4, 3)

        main.addLayout(grid, 1)  # stretch factor 1 so grid grows

        foot = QLabel("Enter to calculate  •  Esc to clear")
        foot.setObjectName("muted")
        foot.setAlignment(Qt.AlignCenter)

        main.addWidget(foot)

        # -------------------------------------------------
        # Scientific panel (hidden initially)
        # -------------------------------------------------

        self.scientific_panel = QWidget()
        self.scientific_panel.setObjectName("scientificPanel")
        self.scientific_panel.setMinimumWidth(250)
        self.scientific_panel.setMaximumWidth(300)

        scientific_layout = QVBoxLayout(self.scientific_panel)
        scientific_layout.setContentsMargins(0, 0, 0, 0)
        scientific_layout.setSpacing(13)

        scientific_title = QLabel("SCIENTIFIC")
        scientific_title.setObjectName("brand")

        scientific_layout.addWidget(scientific_title)

        scientific_grid = QGridLayout()
        scientific_grid.setSpacing(8)

        # Empty strings are placeholder cells (skipped below)
        scientific_keys = [
            ["sin", "cos", "tan", "cot"],
            ["ln", "log", "√", "abs"],
            ["floor", "ceil", "exp", "π"],
            ["x²", "^", "!", ""],
        ]

        for r, row in enumerate(scientific_keys):
            for c, label in enumerate(row):
                if not label:
                    continue

                button = make_button(label, "function")

                button.clicked.connect(
                    lambda checked=False, value=label:
                    self._button_pressed(value)
                )

                scientific_grid.addWidget(button, r, c)

        scientific_layout.addLayout(scientific_grid)
        scientific_layout.addStretch()

        # Add panels to the top-level layout (order matters).
        # Stretch factors: scientific=2, toggle=0, calculator=3, history=1
        outer.addWidget(self.scientific_panel, 2)
        outer.addWidget(self.toggle_button, 0, Qt.AlignVCenter)
        outer.addWidget(calculator, 3)

        # Hidden until the user expands the calculator.
        self.scientific_panel.hide()

        # -------------------------------------------------
        # History panel
        # -------------------------------------------------

        history_panel = QWidget()
        history_layout = QVBoxLayout(history_panel)
        history_layout.setContentsMargins(0, 0, 0, 0)
        history_layout.setSpacing(10)

        history_header = QHBoxLayout()

        history_title = QLabel("HISTORY")
        history_title.setObjectName("brand")

        history_header.addWidget(history_title)
        history_header.addStretch()

        clear_history = QPushButton("Clear")
        clear_history.setProperty("role", "utility")
        clear_history.clicked.connect(self._clear_history)

        history_header.addWidget(clear_history)
        history_layout.addLayout(history_header)

        self.history_list = QListWidget()
        # Double-clicking an entry loads it back into the expression field
        self.history_list.itemDoubleClicked.connect(self._reuse_history)
        self.history_list.setMinimumWidth(180)

        history_layout.addWidget(self.history_list, 1)

        hint = QLabel("Double-click an entry to reuse it")
        hint.setObjectName("muted")
        hint.setWordWrap(True)

        history_layout.addWidget(hint)

        outer.addWidget(history_panel, 1)

    # =========================================================
    # Scientific panel visibility
    # =========================================================

    def _toggle_scientific(self):
        expanded = not self.scientific_panel.isVisible()

        old_width = self.width()
        new_width = self._expanded_width if expanded else self._collapsed_width

        # Keep the window's right edge anchored so it grows/shrinks
        # toward the left instead of jumping to a new location.
        right_edge = self.x() + old_width

        self.scientific_panel.setVisible(expanded)

        # Update the toggle button's arrow direction + tooltip
        if expanded:
            self.toggle_button.setText(">>")
            self.toggle_button.setToolTip("Hide scientific functions")
        else:
            self.toggle_button.setText("<<")
            self.toggle_button.setToolTip("Open scientific functions")

        # Resize first, then reposition so the right edge stays put
        new_x = right_edge - new_width

        self.resize(new_width, self.height())
        self.move(new_x, self.y())

    # =========================================================
    # Input handling
    # =========================================================

    def _insert(self, text):
        """Insert text at the current cursor position (instead of replacing)."""
        cursor = self.expression.cursorPosition()
        current = self.expression.text()

        self.expression.setText(
            current[:cursor] + text + current[cursor:]
        )

        # Place cursor after the inserted text and keep focus
        self.expression.setCursorPosition(cursor + len(text))
        self.expression.setFocus()

    def _button_pressed(self, value):
        """Dispatch a keypad / scientific button press."""

        if value == "AC":
            # Full clear: expression + displayed result
            self.expression.clear()
            self.result.setText("0")

        elif value == "±":
            # Simple sign toggle: insert a minus (not a real toggle)
            self._insert("-")

        elif value == "=":
            self._calculate()

        elif value == "√":
            # √ maps to sqrt( in the expression syntax
            self._insert("sqrt(")

        elif value in (
            "sin", "cos", "tan", "cot",
            "ln", "log", "abs", "exp",
            "floor", "ceil"
        ):
            # Function buttons insert "name(" to save a keystroke
            self._insert(value + "(")

        elif value == "π":
            # π is a recognized name in the engine namespace
            self._insert("π")

        elif value == "x²":
            self._insert("^2")

        elif value == "!":
            self._insert("factorial(")

        else:
            # Everything else (digits, operators, ".", "^")
            self._insert(value)

    # =========================================================
    # Calculation
    # =========================================================

    def _calculate(self):
        expression = self.expression.text().strip()

        if not expression:
            return

        try:
            value = self.engine.evaluate(expression)
            rendered = self._format_result(value)

            self.result.setText(rendered)
            self.last_answer = rendered

            # Replace the expression with the answer so the user
            # can chain calculations.
            self.expression.setText(rendered)
            self.expression.setCursorPosition(len(rendered))

            self.history.add(expression, rendered)

            # Prepend to the history widget (newest at top)
            self.history_list.insertItem(
                0, f"{expression}\n= {rendered}"
            )

        except CalculationError as exc:
            # Engine-level errors (syntax, domain, etc.) are shown
            # as "Error" plus a 4-second status-bar message.
            self.result.setText("Error")
            self.statusBar().showMessage(str(exc), 4000)

    @staticmethod
    def _format_result(value):
        """Render a numeric result cleanly (drop trailing .0, trim digits)."""
        if isinstance(value, float):
            # Whole-number floats display without the ".0"
            if math.isclose(
                value, round(value), rel_tol=0, abs_tol=1e-12
            ):
                return str(round(value))

            # Otherwise show up to 12 significant digits
            return f"{value:.12g}"

        return str(value)

    # =========================================================
    # Angle mode
    # =========================================================

    def _toggle_angle_mode(self):
        # Flip between DEG and RAD
        mode = (
            "RAD"
            if self.engine.angle_mode == "DEG"
            else "DEG"
        )

        self.engine.set_angle_mode(mode)
        self.mode_button.setText(mode)

        self.statusBar().showMessage(
            f"Angle mode: {mode}", 2500
        )

    # =========================================================
    # History
    # =========================================================

    def _clear_history(self):
        self.history.clear()
        self.history_list.clear()

    def _reuse_history(self, item):
        # Each item is two lines: "<expression>\n= <result>".
        # Only the expression is restored.
        expression = item.text().splitlines()[0]

        self.expression.setText(expression)
        self.expression.setFocus()

    # =========================================================
    # Keyboard shortcuts
    # =========================================================

    def _connect_shortcuts(self):
        # Esc → clear input + result
        QShortcut(
            QKeySequence("Escape"),
            self,
            activated=self._clear_expression
        )

        # Ctrl+L → focus the expression field
        QShortcut(
            QKeySequence("Ctrl+L"),
            self,
            activated=self.expression.setFocus
        )

        # Ctrl+Enter → calculate (Enter alone already works via returnPressed)
        QShortcut(
            QKeySequence("Ctrl+Return"),
            self,
            activated=self._calculate
        )

    def _clear_expression(self):
        self.expression.clear()
        self.result.setText("0")
        self.expression.setFocus()