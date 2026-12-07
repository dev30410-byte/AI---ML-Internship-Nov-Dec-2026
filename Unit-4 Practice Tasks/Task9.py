"""
Task 9. Prime toolkit
Write three functions:
•	(a) is_even(n) returns True or False.
•	(b) is_prime(n) returns True or False. Be careful with 0, 1 and 2.
•	(c) count_primes(limit) uses is_prime to count the primes from 1 to limit.
count_primes(50) should give 15.
Bonus: make is_prime faster by checking divisors only up to the square root of n.

"""

import math

def is_even(n):
    return n % 2 == 0


def is_prime(n):

    if n < 2:
        return False

    if n == 2:
        return True

    if is_even(n):
        return False

    for i in range(3, math.isqrt(n) + 1, 2):
        if n % i == 0:
            return False

    return True


def count_primes(limit):
    count = 0

    for n in range(1, limit + 1):
        if is_prime(n):
            count += 1

    return count


print("Even Number Check:")
print("is_even(10):", is_even(10))
print("is_even(7):", is_even(7))


print("\nPrime Number Check:")
print("is_prime(0):", is_prime(0))
print("is_prime(1):", is_prime(1))
print("is_prime(2):", is_prime(2))
print("is_prime(7):", is_prime(7))
print("is_prime(10):", is_prime(10))


print("\nPrime Count:")
print("Primes between 1 and 50:", count_primes(50))