from PySide6.QtWidgets import QPushButton


def make_button(text, role="number", tooltip=""):
    """Create a styled push button with a consistent look."""
    button = QPushButton(text)

    # 'role' is a dynamic Qt property picked up by the stylesheet
    # (e.g. QPushButton[role="operator"] in styles.py)
    button.setProperty("role", role)
    button.setMinimumHeight(48)  # comfortable touch/click target

    if tooltip:
        button.setToolTip(tooltip)

    return button