"""Walk the syntax tree and compute the answer."""
import math

from .errors import CalcError
from .parser import parse

FUNCTIONS = {
    "sqrt": math.sqrt, "sin": math.sin, "cos": math.cos, "tan": math.tan,
    "log": math.log, "abs": abs, "round": round, "floor": math.floor,
    "ceil": math.ceil, "min": min, "max": max,
}
CONSTANTS = {"pi": math.pi, "e": math.e}


class Calculator:
    """Keeps variables between calls, like a calculator memory."""

    def __init__(self):
        self.vars = dict(CONSTANTS)

    def evaluate(self, text):
        value = self._eval(parse(text))
        return int(value) if isinstance(value, float) and value.is_integer() else value

    def _eval(self, node):
        kind = node[0]
        if kind == "num":
            return node[1]
        if kind == "var":
            if node[1] not in self.vars:
                raise CalcError(f"unknown name {node[1]!r}")
            return self.vars[node[1]]
        if kind == "neg":
            return -self._eval(node[1])
        if kind == "assign":
            if node[1] in CONSTANTS:
                raise CalcError(f"cannot change constant {node[1]!r}")
            self.vars[node[1]] = self._eval(node[2])
            return self.vars[node[1]]
        if kind == "call":
            fn = FUNCTIONS.get(node[1])
            if fn is None:
                raise CalcError(f"unknown function {node[1]!r}")
            try:
                return fn(*[self._eval(a) for a in node[2]])
            except (ValueError, TypeError, OverflowError) as exc:
                raise CalcError(f"{node[1]}: {exc}") from None
        _, op, left, right = node
        a, b = self._eval(left), self._eval(right)
        try:
            if op == "+": return a + b
            if op == "-": return a - b
            if op == "*": return a * b
            if op == "/": return a / b
            if op == "%": return a % b
            return a ** b
        except ZeroDivisionError:
            raise CalcError("division by zero") from None
        except OverflowError:
            raise CalcError("number too large") from None


def evaluate(text):
    return Calculator().evaluate(text)
