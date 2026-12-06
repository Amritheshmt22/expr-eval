import sys

from . import Calculator, CalcError


def main():
    calc = Calculator()
    if len(sys.argv) > 1:
        print(calc.evaluate(" ".join(sys.argv[1:])))
        return
    print("exprcalc - type an expression, 'quit' to exit")
    while True:
        try:
            line = input("> ").strip()
        except EOFError:
            break
        if line in ("quit", "exit"):
            break
        if line:
            try:
                print(calc.evaluate(line))
            except CalcError as exc:
                print(f"error: {exc}")


if __name__ == "__main__":
    main()
