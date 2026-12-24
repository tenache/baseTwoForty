# -*- coding: utf-8 -*-
"""
Whole numbers to base 240, as a list of DIGITS. For text, fractions and
reading back, see text240.py.
"""
from inside240 import inside240
from newSystem import newSystem


def base240(x, Printing=True):
    return [inside240(digit, Printing) for digit in newSystem(x)]
