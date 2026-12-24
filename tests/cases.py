"""Prints numbers with their base 240 text, for test_base240.js to compare."""
import json
import os
import random
import sys
from fractions import Fraction

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
from text240 import toText

random.seed(240)
numbers = [Fraction(n) for n in range(500)]
numbers += [Fraction(240 ** k + d) for k in range(2, 12) for d in (-1, 0, 1)]
numbers += [Fraction(1, n) for n in range(2, 100)]
numbers += [Fraction(random.randint(-10 ** 9, 10 ** 9), random.randint(1, 900)) for _ in range(500)]
print(json.dumps([[str(x.numerator), str(x.denominator), toText(x)] for x in numbers]))
