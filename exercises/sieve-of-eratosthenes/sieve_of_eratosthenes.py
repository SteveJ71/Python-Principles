# Sieve of Eratosthenes — efficient prime number generation.
#
# Standard sieve: marks multiples of each prime as composite,
# starting from p² (all smaller multiples already marked).
# Time complexity: O(n log log n). Space: O(n).
#
# Optimised sieve: only tracks odd numbers, halving memory usage.
# Index k represents the number 2k+1.

from math import sqrt
from itertools import chain
from timeit import timeit


def sieve(n):
    is_prime = [True] * (n + 1)
    for p in range(2, round(sqrt(n)) + 1):
        if is_prime[p]:
            for i in range(p * p, n + 1, p):
                is_prime[i] = False
    return is_prime


def optimised_sieve(n):
    n_index = (n - 1) // 2
    is_prime = [True] * (n_index + 1)
    for k in range(1, (round(sqrt(n)) + 1) // 2):
        if is_prime[k]:
            for i in range(2 * k * (k + 1), n_index + 1, 2 * k + 1):
                is_prime[i] = False
    return is_prime


def primes_from_sieve(sieve):
    largest = len(sieve) - 1
    while not sieve[largest]:
        largest -= 1
    return (p for p in range(2, len(sieve)) if sieve[p]), len(str(largest))


def primes_from_optimised_sieve(sieve):
    largest = len(sieve) - 1
    while not sieve[largest]:
        largest -= 1
    return chain((2,), (2 * p + 1 for p in range(1, len(sieve)) if sieve[p])), \
           len(str(largest))


def display(sequence, max_size):
    field_width = max_size + 2
    cols = 80 // field_width
    for i, p in enumerate(sequence):
        print(f'{p:{field_width}}', end='')
        if (i + 1) % cols == 0:
            print()
    print()


if __name__ == '__main__':
    n = 1_000

    print(f'Primes up to {n} (standard sieve):')
    display(*primes_from_sieve(sieve(n)))

    print(f'\nPrimes up to {n} (optimised sieve):')
    display(*primes_from_optimised_sieve(optimised_sieve(n)))

    # Timing comparison for large n
    large_n = 1_000_000
    t1 = timeit(lambda: sieve(large_n), number=3)
    t2 = timeit(lambda: optimised_sieve(large_n), number=3)
    print(f'\nTiming for n={large_n:,} (3 runs):')
    print(f'  Standard:  {t1:.4f}s')
    print(f'  Optimised: {t2:.4f}s')
