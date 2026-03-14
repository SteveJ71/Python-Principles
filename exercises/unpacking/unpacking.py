# Unpacking — extracting values from iterables into variables or arguments.


# --- 1. Unpacking a list into function arguments ---

print('1. Unpacking into function arguments:')

def add(a, b, c):
    return a + b + c

numbers = [1, 2, 3]
result = add(*numbers)
print(result)    # 6


# --- 2. Unpacking a tuple into variables ---

print('\n2. Unpacking a tuple:')

coordinates = (10, 20)
x, y = coordinates
print(x)    # 10
print(y)    # 20


# --- 3. Unpacking a function return value ---

print('\n3. Unpacking a function return:')

def get_coordinates():
    return (10, 20)

x, y = get_coordinates()
print(x)    # 10
print(y)    # 20


# --- 4. Star operator to capture remaining elements ---

print('\n4. Star operator:')

numbers = [1, 2, 3, 4, 5]

first, *rest = numbers
print(first)    # 1
print(rest)     # [2, 3, 4, 5]

*rest, last = numbers
print(rest)     # [1, 2, 3, 4]
print(last)     # 5


# --- 5. Unpacking with zip ---

print('\n5. Unpacking with zip:')

pairs = [(1, 'one'), (2, 'two'), (3, 'three')]
numbers, words = zip(*pairs)

print(numbers)    # (1, 2, 3)
print(words)      # ('one', 'two', 'three')


# --- 6. zip_longest ---
# Like zip but continues until the longest iterable is exhausted.
# Missing values are filled with a specified fill value (default None).

print('\n6. zip_longest:')

from itertools import zip_longest

list1 = [1, 2, 3]
list2 = ['a', 'b']

result = list(zip_longest(list1, list2, fillvalue='N/A'))
print(result)    # [(1, 'a'), (2, 'b'), (3, 'N/A')]
