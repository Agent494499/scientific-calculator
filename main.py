import sys
from PySide6.QtWidgets import QApplication
from ui.window import CalculatorWindow


def main():
    # Create the Qt application object (required before any widgets)
    app = QApplication(sys.argv)

    # Metadata used by Qt internals (settings, etc.)
    app.setApplicationName("AGENT 49's Calculator")
    app.setOrganizationName("agent 49 co")

    # Create and show the main window
    window = CalculatorWindow()
    window.show()

    # Enter the Qt event loop; exit() returns the process exit code
    sys.exit(app.exec())


if __name__ == "__main__":
    main()