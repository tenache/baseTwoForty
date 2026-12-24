# -*- coding: utf-8 -*-
"""
Splits a whole number into its base 240 DIGITS (each one from 0 to 239).

@author: Usuario
"""


def newSystem(x, base=240):
    if x < 0 or x != int(x):
        raise ValueError('newSystem only takes whole numbers from 0 up')
    x = int(x)
    digitList = [x % base]
    x = x // base  # whole-number division: x / base rounds, and breaks big numbers
    while x > 0:
        digitList.append(x % base)
        x = x // base
    digitList.reverse()
    return digitList
