```python
def is_multiply_prime(a):
    # ASSUMPTION: For a <= 1, return False as specified.
    # ASSUMPTION: "exactly three prime numbers counted with multiplicity" means a = p*q*r where p,q,r are primes,
    # possibly equal (e.g., 8 = 2*2*2 is valid).
    # ASSUMPTION: a < 100 as per requirement, so no need for optimization for large numbers.

    if a <= 1:
        return False

    # Helper function to check if a number is prime
    def is_prime(n):
        if n <= 1:
            return False
        if n <= 3:
            return True
        if n % 2 == 0 or n % 3 == 0:
            return False
        i = 5
        while i * i <= n:
            if n % i == 0 or n % (i + 2) == 0:
                return False
            i += 6
        return True

    # Try all combinations of three primes p, q, r such that p*q*r == a
    # Since a < 100, brute force is feasible.
    # Generate all primes up to a
    primes = [x for x in range(2, a + 1) if is_prime(x)]

    for i in primes:
        for j in primes:
            for k in primes:
                if i * j * k == a:
                    return True
    return False
```