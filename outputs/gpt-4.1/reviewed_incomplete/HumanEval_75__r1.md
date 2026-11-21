```python
def is_multiply_prime(a):
    # ASSUMPTION: "Product of exactly three prime numbers" means a = p1 * p2 * p3, where p1, p2, p3 are primes (not necessarily distinct).
    # ASSUMPTION: If a is not an integer or a >= 100, raise ValueError as per requirement.
    # ASSUMPTION: If a <= 1, return False as per requirement.
    # ASSUMPTION: Only standard library is allowed.

    if not isinstance(a, int) or a >= 100:
        raise ValueError("Input must be an integer less than 100.")
    if a <= 1:
        return False

    # Helper function to check for primality
    def is_prime(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for i in range(3, int(n ** 0.5) + 1, 2):
            if n % i == 0:
                return False
        return True

    # Generate all primes <= a
    primes = [p for p in range(2, a + 1) if is_prime(p)]

    # Try all combinations of three primes (with replacement)
    for i in range(len(primes)):
        for j in range(i, len(primes)):
            for k in range(j, len(primes)):
                prod = primes[i] * primes[j] * primes[k]
                if prod == a:
                    return True
                if prod > a:
                    break  # No need to check further in this innermost loop
    return False
```