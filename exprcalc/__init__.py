"""exprcalc: a math expression calculator built with a tokenizer and a recursive descent parser."""
from .evaluator import evaluate, Calculator
from .errors import CalcError

__all__ = ["evaluate", "Calculator", "CalcError"]
__version__ = "1.0.0"
