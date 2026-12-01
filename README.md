# Scientific Calculator

A dark-themed scientific desktop calculator built with Python and PySide6.

## Requirements
- Python 3.10 or newer
- Windows, macOS, or Linux
- PySide6

## Setup (Windows PowerShell)

```powershell
py -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
python main.py
```

If PowerShell blocks activation, use Command Prompt:

```bat
.venv\Scripts\activate.bat
```

## Included
- Arithmetic, parentheses, powers, modulo
- Trigonometry with DEG/RAD mode
- Inverse trigonometry
- Square root, logarithms, exponentials
- Factorial, absolute value, floor, ceiling
- Constants pi and e
- Calculation history
- Keyboard entry and shortcuts

## Expression examples
```text
sin(30)
sqrt(144)
log(1000)
ln(e)
2^8
factorial(5)
(12 + 8) / 4
```

The evaluator uses Python's AST parser and an explicit allowlist. It does not call `eval()`.
