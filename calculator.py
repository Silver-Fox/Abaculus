"""Abaculus: calculator logic.

Evaluates math expressions such as "2 + 3 * 4" or "(2 + 3) ** 2".
Only numbers and basic operators are allowed, so it is safe to use on
text typed by a user (unlike Python's built-in eval()).
"""

import ast
import operator

# Maps each supported operator to the Python function that performs it.
BINARY_OPERATORS = {
    ast.Add: operator.add,       # +
    ast.Sub: operator.sub,       # -
    ast.Mult: operator.mul,      # *
    ast.Div: operator.truediv,   # /
    ast.Pow: operator.pow,       # **
    ast.Mod: operator.mod,       # %
}

UNARY_OPERATORS = {
    ast.UAdd: operator.pos,      # +5
    ast.USub: operator.neg,      # -5
}

# Stops absurdly large powers like 9 ** 99999999 from freezing the program.
MAX_EXPONENT = 1000


class CalculatorError(Exception):
    """Raised when an expression is invalid or cannot be calculated."""


def calculate(expression):
    """Evaluate a math expression string and return the result."""
    expression = expression.strip()
    if not expression:
        raise CalculatorError("empty expression")

    try:
        # Python's parser handles precedence and parentheses for us.
        tree = ast.parse(expression, mode="eval")
    except SyntaxError:
        raise CalculatorError("invalid expression")

    return _evaluate(tree.body)


def _evaluate(node):
    """Recursively evaluate one node of the parsed expression."""
    # A plain number, like 7 or 3.14
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, float)) and not isinstance(node.value, bool):
            return node.value
        raise CalculatorError("only numbers are allowed")

    # Two values with an operator between them, like 2 + 3
    if isinstance(node, ast.BinOp) and type(node.op) in BINARY_OPERATORS:
        left = _evaluate(node.left)
        right = _evaluate(node.right)

        if isinstance(node.op, ast.Pow) and abs(right) > MAX_EXPONENT:
            raise CalculatorError("exponent too large")

        try:
            return BINARY_OPERATORS[type(node.op)](left, right)
        except ZeroDivisionError:
            raise CalculatorError("division by zero")
        except OverflowError:
            raise CalculatorError("result too large")

    # A sign in front of a value, like -5
    if isinstance(node, ast.UnaryOp) and type(node.op) in UNARY_OPERATORS:
        return UNARY_OPERATORS[type(node.op)](_evaluate(node.operand))

    raise CalculatorError("unsupported expression")
