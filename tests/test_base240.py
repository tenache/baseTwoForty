import os
import random
import sys
import unittest
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from base240 import base240
from inside240 import factors, inside240, spellings, symbols
from newSystem import newSystem
from text240 import fractionDigits, fromText, toText


def value(digits):
    total = 0
    for digit in digits:
        total = total * 240 + digit
    return total


def biggestFirst(x):
    """How the first version spelled a DIGIT."""
    read = []
    for factor in factors:
        if x >= factor:
            read.append(factor)
            x -= factor
    return read + ([x] if x else [])


class TestBase240(unittest.TestCase):
    def test_readme_examples(self):
        self.assertEqual(base240(240, False), [['1'], ['0']])
        self.assertEqual(base240(361, False), [['1'], [symbols[120], '1']])
        self.assertEqual(base240(0, False), [['0']])

    def test_big_numbers(self):
        for k in range(1, 30):
            for x in (240 ** k - 1, 240 ** k, 240 ** k + 1):
                digits = newSystem(x)
                self.assertEqual(value(digits), x)
                self.assertTrue(all(0 <= d < 240 for d in digits))

    def test_spellings(self):
        self.assertEqual(sorted(spellings), list(range(240)))
        for x, read in spellings.items():
            self.assertEqual(sum(read), x)
        changed = [x for x in range(240) if spellings[x] != biggestFirst(x)]
        self.assertEqual(changed, [108, 228])

    def test_special_symbols_are_fractions(self):
        for n in (2, 3, 4, 5, 6, 8, 10, 12):
            self.assertEqual(toText(Fraction(1, n)), '0 . ' + symbols[240 // n])

    def test_what_repeats(self):
        def repeating(base):
            return [n for n in range(2, 13) if fractionDigits(Fraction(1, n), base)[1]]
        self.assertEqual(repeating(240), [7, 11])
        self.assertEqual(repeating(10), [3, 6, 7, 9, 11, 12])
        self.assertEqual(repeating(2520), [11])

    def test_there_and_back(self):
        random.seed(1)
        for _ in range(3000):
            x = Fraction(random.randint(-10 ** 12, 10 ** 12), random.randint(1, 900))
            self.assertEqual(fromText(toText(x)), x)

    def test_bad_text(self):
        for text in ('', '-', '/', '1/', '/1', '1.', '.1', '1..2', '12', 'AA', '00', '01', 'K',
                     '1.()', '1.(2', '1.2(3)', '1.(2)3', '1.(2)/3', '1.2/', '(1)', '--1',
                     symbols[120] + symbols[80] + symbols[60]):
            with self.assertRaises(ValueError, msg=text):
                fromText(text)

    def test_bad_numbers(self):
        for x in (-1, 0.5):
            with self.assertRaises(ValueError):
                newSystem(x)
        for x in (-1, 240):
            with self.assertRaises(ValueError):
                inside240(x, False)


if __name__ == '__main__':
    unittest.main()
