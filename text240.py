# -*- coding: utf-8 -*-
"""
Base 240 as text, both ways and with fractions.

DIGITS are separated by "/", the point is ".", and the part that repeats
forever goes in brackets:

    toText(2520)           'A / Ω'
    toText(Fraction(1, 3)) '0 . ƶ'
    toText(Fraction(1, 7)) '0 . (Ȣ 4 / ƍ 8 / Ω H)'
    fromText('0 . ƶ')      Fraction(1, 3)
"""
import re
from fractions import Fraction

from inside240 import inside240, symbols
from newSystem import newSystem

values = {symbol: value for value, symbol in symbols.items()}


def fractionDigits(x, base=240, most=1000):
    """The DIGITS after the point, for 0 <= x < 1: (fixed, repeating)."""
    x = Fraction(x)
    rest, bottom = x.numerator, x.denominator
    digits, seen = [], {}
    while rest and rest not in seen:
        if len(digits) == most:
            raise ValueError('more than %d DIGITS before it repeats' % most)
        seen[rest] = len(digits)
        digits.append(rest * base // bottom)
        rest = rest * base % bottom
    start = seen[rest] if rest else len(digits)
    return digits[:start], digits[start:]


def toText(x):
    x = Fraction(x)
    sign, x = ('-' if x < 0 else ''), abs(x)
    whole = x.numerator // x.denominator
    fixed, repeating = fractionDigits(x - whole)

    def write(digits):
        return ' / '.join(' '.join(inside240(d, False)) for d in digits)

    text = sign + write(newSystem(whole))
    if fixed or repeating:
        parts = [write(fixed)] if fixed else []
        if repeating:
            parts.append('(' + write(repeating) + ')')
        text += ' . ' + ' / '.join(parts)
    return text


def readDigit(text):
    if text == '0':
        return 0
    if not text:
        raise ValueError('there is an empty DIGIT')
    read = []
    for symbol in text:
        if symbol not in values:
            raise ValueError('%r is not a symbol of this system' % symbol)
        read.append(values[symbol])
    if len(set(read)) < len(read) or sum(v < 20 for v in read) > 1:
        raise ValueError('%r repeats a symbol or has two small ones' % text)
    if sum(read) >= 240:
        raise ValueError('%r adds up to 240 or more' % text)
    return sum(read)


def fromText(text):
    text = re.sub(r'\s', '', text)
    match = re.fullmatch(
        r'(-?)([^-.()]+)(?:\.(?:([^-.()]+?)(?:/(?=\()|$))?(?:\(([^-.()]+)\))?)?', text)
    if not match or text.endswith('.'):
        raise ValueError('that is not a number in this system')
    sign, whole, fixed, repeating = match.groups()

    def read(part):
        digits = [readDigit(d) for d in part.split('/')] if part else []
        number = 0
        for digit in digits:
            number = number * 240 + digit
        return number, 240 ** len(digits)

    x = Fraction(read(whole)[0])
    number, size = read(fixed)
    x += Fraction(number, size)
    if repeating:
        number, period = read(repeating)
        x += Fraction(number, size * (period - 1))
    return -x if sign else x
