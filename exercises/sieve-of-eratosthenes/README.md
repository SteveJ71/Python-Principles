# Sieve of Eratosthenes

An efficient algorithm for finding all prime numbers up to a given limit. See [Sieve of Eratosthenes — Wikipedia](https://en.wikipedia.org/wiki/Sieve_of_Eratosthenes).

## Algorithm

Start with a list marking all numbers as prime. For each prime `p`, mark all multiples of `p` starting from `p²` as composite. Numbers that remain marked prime after all iterations are prime.

Time complexity: **O(n log log n)**. Space: **O(n)**.

## Optimised version

Only tracks odd numbers — even numbers (except 2) are never prime. This halves memory usage. Index `k` in the sieve represents the number `2k+1`.

## Run

```bash
python sieve_of_eratosthenes.py
```

Displays primes up to 1,000 and times both versions for n = 1,000,000.
