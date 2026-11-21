```python
def is_multiply_prime(a):
    # ASSUMPTION: "product of prime numbers counted with multiplicity" means any integer > 1 that can be written as a product of primes (with possible repeats), i.e., any integer > 1 that is not 1.
    # ASSUMPTION: 1 and numbers <= 1 are not considered products of primes.
    # ASSUMPTION: 0 and negative numbers are not considered products of primes.
    # ASSUMPTION: For a < 100, we only need to check a in range(-infty, 100).
    if a <= 1:
        return False

    n = a
    # List of primes less than 100
    primes = [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61, 67, 71, 73, 79, 83, 89, 97]
    for p in primes:
        while n % p == 0:
            n //= p
    # If after dividing out all primes, n == 1, then a is a product of primes (with multiplicity)
    return n == 1
```