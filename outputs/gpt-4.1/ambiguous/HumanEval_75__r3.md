```python
def is_multiply_prime(a):
    # ASSUMPTION: "built from three prime numbers" means a == p1 * p2 * p3 for primes p1, p2, p3 (not necessarily distinct).
    # ASSUMPTION: For a <= 1, always return False as per requirement.
    # ASSUMPTION: a < 100 as per requirement, so no need to handle a >= 100.
    # ASSUMPTION: Only positive integers are considered for a, as per the context of multiplication of primes.

    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n ** 0.5) + 1):
            if n % i == 0:
                return False
        return True

    if a <= 1:
        return False

    # Generate all primes less than or equal to a
    primes = [p for p in range(2, a + 1) if is_prime(p)]

    # Try all combinations of three primes (with replacement)
    for i in range(len(primes)):
        for j in range(len(primes)):
            for k in range(len(primes)):
                if primes[i] * primes[j] * primes[k] == a:
                    return True
    return False
```