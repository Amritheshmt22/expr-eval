# expr-eval (exprcalc)

A math expression calculator in pure Python (standard library only). You type `2 * (3 + 4) ^ 2` and it prints `98`. It is built the way real interpreters are built: a tokenizer, a parser and an evaluator.

## What it does

- Operators `+ - * / %` and power (`**` or `^`), with brackets and unary minus
- Functions: `sqrt sin cos tan log abs round floor ceil min max`
- Constants `pi` and `e`
- Variables that stay between lines in the REPL (`r = 3`, then `pi * r ^ 2`)
- Clear errors for bad input (division by zero, unknown names, missing brackets)

## How it works

1. The tokenizer (`tokenizer.py`) cuts the text into numbers, names, operators and brackets.
2. The parser (`parser.py`) uses recursive descent. One small function per precedence level, so `*` binds tighter than `+`, and `**` is right associative. It builds a tree.
3. The evaluator (`evaluator.py`) walks the tree and computes the result. A `Calculator` object keeps variables.

## Key files

| File | Purpose |
| --- | --- |
| `exprcalc/tokenizer.py` | text to tokens |
| `exprcalc/parser.py` | tokens to syntax tree (grammar in the docstring) |
| `exprcalc/evaluator.py` | tree to answer, functions, variables |
| `exprcalc/__main__.py` | command line and REPL |
| `tests/` | 11 unit tests |

## How to run

```bash
python -m exprcalc "2 * (3 + 4) ^ 2"   # 98
python -m exprcalc                      # interactive mode
python -m unittest discover -v          # tests
```

## What I learned

- A grammar maps directly to code: one function per precedence level.
- `-2 ** 2` is `-4`: power binds tighter than unary minus.
- Turning every failure into one error type keeps the REPL from crashing.

## AI assistance

This project was planned, written and tested with an AI assistant working on behalf of the repository owner. The code was run and tested before upload (11 passing tests).
