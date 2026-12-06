"""Recursive descent parser. Builds a small tuple-based syntax tree.

Grammar (lowest to highest precedence):
    statement := NAME '=' expr | expr
    expr      := term (('+' | '-') term)*
    term      := unary (('*' | '/' | '%') unary)*
    unary     := '-' unary | power
    power     := atom ('**' unary)?        (right associative)
    atom      := NUMBER | NAME | NAME '(' args ')' | '(' expr ')'
"""
from .errors import CalcError
from .tokenizer import tokenize


class Parser:
    def __init__(self, text):
        self.tokens = tokenize(text)
        self.i = 0

    def peek(self):
        return self.tokens[self.i]

    def next(self):
        tok = self.tokens[self.i]
        self.i += 1
        return tok

    def accept(self, *ops):
        kind, val = self.peek()
        if kind == "op" and val in ops:
            self.i += 1
            return val
        return None

    def expect(self, op):
        if not self.accept(op):
            raise CalcError(f"expected {op!r}")

    def parse(self):
        tree = self.statement()
        if self.peek()[0] != "end":
            raise CalcError(f"unexpected {self.peek()[1]!r}")
        return tree

    def statement(self):
        if self.peek()[0] == "name" and self.tokens[self.i + 1] == ("op", "="):
            name = self.next()[1]
            self.next()
            return ("assign", name, self.expr())
        return self.expr()

    def expr(self):
        node = self.term()
        while True:
            op = self.accept("+", "-")
            if not op:
                return node
            node = ("bin", op, node, self.term())

    def term(self):
        node = self.unary()
        while True:
            op = self.accept("*", "/", "%")
            if not op:
                return node
            node = ("bin", op, node, self.unary())

    def unary(self):
        if self.accept("-"):
            return ("neg", self.unary())
        return self.power()

    def power(self):
        base = self.atom()
        if self.accept("**"):
            return ("bin", "**", base, self.unary())
        return base

    def atom(self):
        kind, val = self.next()
        if kind == "num":
            return ("num", val)
        if kind == "name":
            if self.accept("("):
                args = []
                if not self.accept(")"):
                    args.append(self.expr())
                    while self.accept(","):
                        args.append(self.expr())
                    self.expect(")")
                return ("call", val, args)
            return ("var", val)
        if kind == "op" and val == "(":
            node = self.expr()
            self.expect(")")
            return node
        raise CalcError("unexpected end of expression" if kind == "end" else f"unexpected {val!r}")


def parse(text):
    return Parser(text).parse()
