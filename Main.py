# -*- coding: utf-8 -*-
"""
Type a number or a fraction, see it in base 240. Type base 240, see the number.
"""
from fractions import Fraction

from inside240 import factors, symbols
from text240 import fromText, toText


def main():
    print('The symbols from 1 to 19:')
    print(' '.join(symbols[n] for n in range(1, 20)))
    print('The special ones, each a neat piece of 240:')
    for factor in factors:
        print('  %s  %3d = 1/%d' % (symbols[factor], factor, 240 // factor))
    print()
    print('Print any number and try to figure out this system: 361, 5/8, 0.75')
    print('To go the other way, start with =, like this: = A / ' + symbols[120])
    print('Type q to quit')

    while True:
        text = input('Number: ').strip()
        if text.lower() == 'q':
            break
        try:
            if text.startswith('='):
                print(fromText(text[1:]))
            else:
                print(toText(Fraction(text.replace(' ', ''))))
        except (ValueError, ZeroDivisionError) as error:
            print('I could not read that: %s' % error)


if __name__ == "__main__":
    main()
