import unittest

from exprcalc.errors import CalcError
from exprcalc.tokenizer import tokenize


class TokenizerTests(unittest.TestCase):
    def test_basic(self):
        self.assertEqual(tokenize("1+x"), [("num", 1.0), ("op", "+"), ("name", "x"), ("end", None)])

    def test_power_forms(self):
        self.assertEqual(tokenize("2^3")[1], ("op", "**"))
        self.assertEqual(tokenize("2**3")[1], ("op", "**"))

    def test_decimals(self):
        self.assertEqual(tokenize(".5 3.")[0:2], [("num", 0.5), ("num", 3.0)])

    def test_bad_character(self):
        with self.assertRaises(CalcError):
            tokenize("2 $ 3")


if __name__ == "__main__":
    unittest.main()
