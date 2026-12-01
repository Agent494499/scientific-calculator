
import ast
import math
import operator

from calculator.functions import build_namespace


_BINARY = {
    ast.Add: operator.add,
    ast.Sub: operator.sub,
    ast.Mult: operator.mul,
    ast.Div: operator.truediv,
    ast.Pow: operator.pow,
    ast.Mod: operator.mod,
}

_UNARY = {
    ast.UAdd: operator.pos,
    ast.USub: operator.neg,
}


class CalculationError(ValueError):
    pass


def normalize_parentheses(expression: str) -> str:
    """
    Automatically correct unbalanced parentheses.

    1. Removes closing parentheses without a matching opening parenthesis.
    2. Adds missing closing parentheses at the end.
    """

    result = []
    open_count = 0

    for char in expression:

        if char == "(":
            open_count += 1
            result.append(char)

        elif char == ")":
            if open_count > 0:
                open_count -= 1
                result.append(char)
            # Ignore unmatched closing parentheses.

        else:
            result.append(char)

    # Add missing closing parentheses.
    result.extend(")" * open_count)

    return "".join(result)


class CalculatorEngine:
    """Small AST-based evaluator. It never uses Python eval()."""

    def __init__(self):
        self.angle_mode = "DEG"

    def set_angle_mode(self, mode):
        if mode not in ("DEG", "RAD"):
            raise ValueError("Angle mode must be DEG or RAD")

        self.angle_mode = mode

    def evaluate(self, expression: str):
        expression = expression.strip()

        if not expression:
            raise CalculationError("Enter an expression")

        expression = (
            expression.replace("×", "*")
            .replace("÷", "/")
            .replace("−", "-")
            .replace("^", "**")
            .replace("π", "pi")
        )

        # Automatically correct parentheses before parsing.
        expression = normalize_parentheses(expression)

        try:
            tree = ast.parse(expression, mode="eval")

            result = self._visit(
                tree.body,
                build_namespace(self.angle_mode)
            )

            if isinstance(result, complex):
                raise CalculationError(
                    "Complex results are not supported"
                )

            if isinstance(result, float) and not math.isfinite(result):
                raise CalculationError("Result is not finite")

            return result

        except CalculationError:
            raise

        except ZeroDivisionError:
            raise CalculationError("Cannot divide by zero")

        except (SyntaxError, TypeError):
            raise CalculationError("Invalid expression")

        except (ValueError, OverflowError):
            raise CalculationError("Math domain or range error")

        except Exception as exc:
            raise CalculationError(str(exc))

    def _visit(self, node, namespace):

        if isinstance(node, ast.Constant) and type(node.value) in (int, float):
            return node.value

        if isinstance(node, ast.Name):
            if node.id in namespace and not callable(namespace[node.id]):
                return namespace[node.id]

            raise CalculationError(f"Unknown name: {node.id}")

        if isinstance(node, ast.BinOp) and type(node.op) in _BINARY:
            left = self._visit(node.left, namespace)
            right = self._visit(node.right, namespace)

            if isinstance(node.op, ast.Pow) and abs(right) > 10000:
                raise CalculationError("Exponent is too large")

            return _BINARY[type(node.op)](left, right)

        if isinstance(node, ast.UnaryOp) and type(node.op) in _UNARY:
            return _UNARY[type(node.op)](
                self._visit(node.operand, namespace)
            )

        if isinstance(node, ast.Call) and isinstance(node.func, ast.Name):
            fn = namespace.get(node.func.id)

            if not callable(fn) or node.keywords or len(node.args) != 1:
                raise CalculationError("Unsupported function call")

            arg = self._visit(node.args[0], namespace)

            if node.func.id == "factorial":
                if not isinstance(arg, int) or arg < 0 or arg > 170:
                    raise CalculationError(
                        "Factorial requires an integer from 0 to 170"
                    )

            return fn(arg)

        raise CalculationError("Unsupported expression")
