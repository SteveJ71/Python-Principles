# Roman numeral conversion — both directions.
#
# Roman to integer: scan right to left; subtract when a smaller value
# precedes a larger one (e.g. IV = 5 - 1 = 4).
#
# Integer to Roman: greedily subtract the largest symbol value that fits,
# including subtractive pairs (CM, CD, XC, XL, IX, IV).

import sys


ROMAN_VALUES = [
    (1000, 'M'),  (900, 'CM'), (500, 'D'),  (400, 'CD'),
    (100,  'C'),  (90,  'XC'), (50,  'L'),  (40,  'XL'),
    (10,   'X'),  (9,   'IX'), (5,   'V'),  (4,   'IV'),
    (1,    'I'),
]

SYMBOL_VALUES = {s: v for v, s in ROMAN_VALUES}


def roman_to_int(numeral):
    result = 0
    prev = 0
    for char in reversed(numeral.upper()):
        curr = SYMBOL_VALUES[char]
        if curr < prev:
            result -= curr
        else:
            result += curr
        prev = curr
    return result


def int_to_roman(n):
    result = ''
    for value, symbol in ROMAN_VALUES:
        while n >= value:
            result += symbol
            n -= value
    return result


if __name__ == '__main__':
    if len(sys.argv) == 2:
        arg = sys.argv[1]
        if arg.isdigit():
            print(int_to_roman(int(arg)))
        else:
            print(roman_to_int(arg))
    else:
        # Interactive demo
        examples = [1, 4, 9, 14, 40, 90, 399, 1994, 2024]
        print('Integer → Roman:')
        for n in examples:
            print(f'  {n:>6} → {int_to_roman(n)}')
        print()
        print('Roman → Integer:')
        for n in examples:
            r = int_to_roman(n)
            print(f'  {r:<10} → {roman_to_int(r)}')
