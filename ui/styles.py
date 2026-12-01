# Global Qt stylesheet (QSS). Selectors like QPushButton[role="..."]
# style buttons based on the dynamic property set in make_button().
# This file has no logic, so only the top-level structure is annotated.

APP_STYLE = """
/* ---- Base window / widget colors and font ---- */
QMainWindow, QWidget {
    background: #121417;
    color: #F3F4F6;
    font-family: 'Segoe UI';
    font-size: 14px;
}

/* ---- Header labels ---- */
QLabel#brand {
    color: #F3F4F6;
    font-size: 18px;
    font-weight: 700;
}

QLabel#muted {
    color: #929AA5;
}

QLabel#result {
    color: #FFFFFF;
    font-size: 32px;
    font-weight: 600;
}

/* ---- Display panel frame ---- */
QFrame#display {
    background: #1B1F24;
    border: 1px solid #303740;
    border-radius: 14px;
}

/* ---- Expression input ---- */
QLineEdit {
    background: #1B1F24;
    color: #E7EAEE;
    border: 1px solid #303740;
    border-radius: 12px;
    padding: 12px;
    font-size: 19px;
    selection-background-color: #00A884;
}

/* ---- Base button styling + interaction states ---- */
QPushButton {
    background: #252A31;
    color: #F3F4F6;
    border: 1px solid #303740;
    border-radius: 10px;
    padding: 12px;
    font-size: 15px;
    font-weight: 600;
}

QPushButton:hover {
    background: #343B45;
    border-color: #596574;
}

QPushButton:pressed {
    background: #414B58;
}

/* ---- Button variants driven by the 'role' property ---- */
QPushButton[role="number"] {
    background: #20252B;
}

QPushButton[role="number"]:hover {
    background: #303740;
}

QPushButton[role="operator"] {
    background: #343B45;
    color: #8FDCC8;
}

QPushButton[role="utility"] {
    background: #20262D;
    color: #B7C0CB;
}

QPushButton[role="function"] {
    background: #202B2C;
    color: #8FDCC8;
}

QPushButton[role="function"]:hover {
    background: #2B4140;
    border-color: #00A884;
}

QPushButton[role="equals"] {
    background: #00A884;
    color: #071B17;
    border: none;
    font-size: 19px;
}

QPushButton[role="equals"]:hover {
    background: #19BC9A;
}

QPushButton[role="mode"] {
    background: #20262D;
    color: #8FDCC8;
}

QPushButton[role="toggle"] {
    background: #20262D;
    color: #8FDCC8;
    border: 1px solid #303740;
    border-radius: 9px;
    padding: 5px 2px;
    font-size: 13px;
    font-weight: 700;
}

QPushButton[role="toggle"]:hover {
    background: #343B45;
    border-color: #00A884;
}

QPushButton[role="toggle"]:pressed {
    background: #414B58;
}
/* ---- History list ---- */
QListWidget {
    background: #1B1F24;
    border: 1px solid #303740;
    border-radius: 10px;
    padding: 6px;
    color: #DCE1E7;
}

QListWidget::item {
    padding: 9px;
    border-bottom: 1px solid #303740;
}

QListWidget::item:selected {
    background: #24443D;
}
"""
