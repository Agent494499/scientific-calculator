import math


def build_namespace(angle_mode: str):
    """Return the allowed mathematical names for the expression evaluator."""

    # Pick a converter that turns the user's angle into radians.
    # In RAD mode, values are used as-is (identity lambda).
    to_angle = (
        math.radians
        if angle_mode == "DEG"
        else lambda x: x
    )

    # Wrap the standard trig functions so they respect the angle mode.
    def sin(x):
        return math.sin(to_angle(x))

    def cos(x):
        return math.cos(to_angle(x))

    def tan(x):
        return math.tan(to_angle(x))

    def cot(x):
        # cot(x) = cos(x) / sin(x); undefined when sin(x) == 0
        angle = to_angle(x)
        sine = math.sin(angle)

        # isclose guards against tiny floating-point residue that
        # would otherwise trigger a ZeroDivisionError near multiples of π.
        if math.isclose(sine, 0.0, abs_tol=1e-15):
            raise ValueError("Cotangent is undefined at this angle")

        return math.cos(angle) / sine

    # The namespace dict is what the evaluator will treat as "globals"
    # (i.e. the only names a user expression is allowed to reference).
    return {
        "sin": sin,
        "cos": cos,
        "tan": tan,
        "cot": cot,

        "sqrt": math.sqrt,
        "log": math.log10,   # log() is base-10 by convention here
        "ln": math.log,      # natural log

        "abs": abs,
        "exp": math.exp,

        "floor": math.floor,
        "ceil": math.ceil,
        "factorial": math.factorial,

        "pi": math.pi,
        "e": math.e,
    }