"""Abaculus: command-line calculator.

Type a math expression and press Enter. Type "quit" or "exit" to leave.
"""

from calculator import calculate, CalculatorError

PROMPT = "> "
EXIT_WORDS = {"quit", "exit", "q"}


def format_result(value):
    """Show 5.0 as 5, but leave real decimals like 2.5 alone."""
    if isinstance(value, float) and value.is_integer():
        return str(int(value))
    return str(value)


def main():
    print("Abaculus calculator. Type an expression, or 'quit' to exit.")

    while True:
        try:
            text = input(PROMPT)
        except (EOFError, KeyboardInterrupt):
            # Ctrl+D or Ctrl+C: leave cleanly instead of showing a traceback.
            print()
            break

        if text.strip().lower() in EXIT_WORDS:
            break

        if not text.strip():
            continue

        try:
            print(format_result(calculate(text)))
        except CalculatorError as error:
            print(f"Error: {error}")


if __name__ == "__main__":
    main()
