# Scientific Calculator

A desktop scientific calculator built with **Python** and **PySide6**, featuring a modern dark interface, scientific functions, calculation history, and a safe mathematical expression evaluator.

The project is designed with a modular architecture that separates the user interface, mathematical operations, expression evaluation, and calculation history.

## Features

### Standard Calculator
- Basic arithmetic: addition, subtraction, multiplication, and division
- Modulo operation (`%`)
- Decimal numbers
- Clear expression
- Parentheses support
- Mathematical operator precedence

### Scientific Functions
- Trigonometric functions: `sin`, `cos`, `tan`, `cot`
- Square root: `sqrt`
- Natural logarithm: `ln`
- Base-10 logarithm: `log`
- Absolute value: `abs`
- Exponential function: `exp`
- Rounding functions: `floor`, `ceil`
- Factorial: `factorial`
- Mathematical constants: `π`, `e`
- Power and square operations

### Additional Features
- **DEG/RAD mode:** Switch between degrees and radians.
- **Calculation history:** View previous calculations and reuse expressions.
- **Expandable scientific panel:** Show or hide scientific functions using a toggle button.
- **Automatic parenthesis correction:** Missing closing parentheses are automatically added, and unmatched extra closing parentheses are ignored.
- **Keyboard support:** Enter expressions using the keyboard and calculate them with keyboard shortcuts.
- **Dark interface:** Graphite-inspired theme with subtle hover and pressed effects.

## Screenshots

Add screenshots of your application here.

Suggested screenshots:
- Standard calculator interface
- Expanded scientific calculator interface
- Calculation history

## Technologies

| Technology | Purpose |
|---|---|
| Python 3 | Main programming language |
| PySide6 | Desktop graphical user interface |
| Python AST | Safe mathematical expression parsing |
| Python `math` module | Mathematical functions and constants |

## Project Structure

```text
scientific-calculator/
│
├── main.py
│
├── calculator/
│   ├── __init__.py
│   ├── engine.py
│   ├── functions.py
│   └── history.py
│
├── ui/
│   ├── __init__.py
│   ├── window.py
│   ├── buttons.py
│   └── styles.py
│
├── requirements.txt
├── README.md
└── .gitignore
```

### Architecture

The project follows a modular structure:

- **main.py:** Application entry point.
- **calculator/engine.py:** Parses and evaluates mathematical expressions using Python's AST.
- **calculator/functions.py:** Defines the available mathematical functions and constants.
- **calculator/history.py:** Manages calculation history.
- **ui/window.py:** Builds the main calculator window and connects UI components.
- **ui/buttons.py:** Provides reusable button creation.
- **ui/styles.py:** Contains the application's stylesheet.

## Installation

### Requirements

- Python 3.10 or newer
- pip
- Windows, Linux, or macOS

### 1. Clone the repository

```bash
git clone <YOUR-REPOSITORY-URL>
cd scientific-calculator
```

### 2. Create a virtual environment

```bash
python -m venv .venv
```

### 3. Activate the virtual environment

**Windows:**

```bash
.venv\Scripts\activate
```

**Linux / macOS:**

```bash
source .venv/bin/activate
```

### 4. Install dependencies

```bash
pip install -r requirements.txt
```

### 5. Run the application

```bash
python main.py
```

## Usage

Enter a mathematical expression using the calculator buttons or your keyboard.

### Examples

| Expression | Description |
|---|---|
| `12 + 8` | Addition |
| `15 × 4` | Multiplication |
| `sqrt(25)` | Square root |
| `sin(30)` | Sine (DEG mode) |
| `cos(60)` | Cosine (DEG mode) |
| `log(100)` | Base-10 logarithm |
| `ln(e)` | Natural logarithm |
| `factorial(5)` | Factorial |
| `2^3` | Power |
| `abs(-15)` | Absolute value |

**Note:** The `%` operator currently represents modulo (remainder), not percentage calculations.

## Expression Evaluation and Safety

The calculator uses Python's **Abstract Syntax Tree (AST)** to parse and evaluate mathematical expressions.

Instead of using Python's `eval()` function, the expression evaluator processes supported mathematical operations and explicitly allowed functions.

This approach provides better control over which expressions can be executed.

Supported operations include:

- Arithmetic operators: `+`, `-`, `*`, `/`, `**`, `%`
- Unary operators: `+`, `-`
- Mathematical constants
- Approved mathematical functions
- Function argument validation

The evaluator does not provide arbitrary Python code execution.

## Configuration

The calculator supports two angle modes:

- **DEG:** Trigonometric functions interpret inputs as degrees.
- **RAD:** Trigonometric functions interpret inputs as radians.

You can switch between these modes using the button in the calculator interface.

## Future Improvements

Potential development directions:

- More scientific and statistical functions
- Improved expression editing
- Calculation history persistence
- Customizable themes
- More keyboard shortcuts
- Unit conversions
- Graph plotting
- Improved error messages

## License

No license has been specified yet.

If you intend to make this project open source, consider adding an appropriate license file.

---

**Built with Python and PySide6.**
