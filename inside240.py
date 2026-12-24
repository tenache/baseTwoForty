# -*- coding: utf-8 -*-
"""
Writes one DIGIT (0 to 239) with the symbols of the system.

@author: Usuario
"""
from itertools import combinations

# 1/2, 1/3, 1/4, 1/5, 1/6, 1/8, 1/10 and 1/12 of 240
factors = [120, 80, 60, 48, 40, 30, 24, 20]
charsUni = [937, 438, 397, 606, 662, 546, 580, 1039]
symbols = {factor: chr(code) for factor, code in zip(factors, charsUni)}
for n in range(1, 10):
    symbols[n] = str(n)
for n in range(10, 20):
    symbols[n] = chr(n + 55)  # A to J


def shortestSpellings():
    """For each DIGIT, the fewest values that add up to it. In a tie, the one
    that starts with the biggest symbol wins."""
    best = {}
    for howMany in range(len(factors) + 1):
        for big in combinations(factors, howMany):
            for unit in range(20):
                values = list(big) + ([unit] if unit else [])
                total = sum(values)
                if total >= 240:
                    continue
                old = best.get(total)
                if old is None or (-len(values), values) > (-len(old), old):
                    best[total] = values
    return best


spellings = shortestSpellings()


def inside240(x, Printing=True):
    if x not in spellings:
        raise ValueError('a DIGIT goes from 0 to 239')
    digits = [symbols[value] for value in spellings[x]] or ['0']
    if Printing:
        print(" ".join(digits))
    return digits
