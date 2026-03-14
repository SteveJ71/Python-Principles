# Lambda functions — anonymous functions defined with the lambda keyword.
#
# Syntax: lambda <parameters>: <expression>
#
# Most useful when passing a short function as an argument,
# such as a sort key, without needing to define a named function.

# --- Sorting with a named function ---

names = ['Geoff', 'Kim', 'Louise', 'Tam', 'Helen']

def last_letter(name):
    return name[-1]

names.sort(key=last_letter)
print('Sorted by last letter (named function):')
print(names)

# --- Sorting with a lambda ---
# Same result, no need to define a separate function.

names.sort(key=lambda name: name[-1])
print('Sorted by last letter (lambda):')
print(names)

# --- Lambda with multiple parameters ---

print((lambda a, b: a + b)(5, 9))      # 14

# --- Assigning a lambda to a variable ---
# Useful for reuse without a full def statement.

power = lambda a, b: a ** b
print(power(2, 4))    # 16

# --- Equivalent named function ---

def power_named(a, b):
    return a ** b

print(power_named(2, 4))    # 16
