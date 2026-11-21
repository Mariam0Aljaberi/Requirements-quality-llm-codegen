```python
def is_multiply_prime(a):
    # ASSUMPTION: "built from three prime numbers" means a = p1 * p2 * p3 where p1, p2, p3 are primes (not necessarily distinct).
    # ASSUMPTION: a must be greater than 1 to be considered (as per requirement).
    # ASSUMPTION: primes considered are standard primes starting from 2.
    # ASSUMPTION: since a < 100, we only consider primes up to 97.

    if a <= 1 or a >= 100:
        return False

    # Helper function to check if a number is prime
    def is_prime(n):
        if n < 2:
            return False
        if n == 2:
            return True
        if n % 2 == 0:
            return False
        for i in range(3, int(n**0.5) + 1, 2):
            if n % i == 0:
                return False
        return True

    # Generate list of primes up to 97
    primes = [p for p in range(2, 98) if is_prime(p)]

    # Check all combinations of three primes (with repetition)
    for i in primes:
        for j in primes:
            for k in primes:
                if i * j * k == a:
                    return True
    return False
```