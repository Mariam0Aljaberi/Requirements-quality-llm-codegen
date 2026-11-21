```python
def is_multiply_prime(a):
    # ASSUMPTION: "built from three prime numbers" means a == p1 * p2 * p3 for primes p1, p2, p3 (not sum).
    # ASSUMPTION: The same prime may be used more than once, so repetitions are allowed.
    # ASSUMPTION: For a <= 1, always return False as per requirement.
    # ASSUMPTION: a < 100 as per requirement, so we only need to consider a in [2, 99].
    # ASSUMPTION: Only standard library is allowed.

    if a <= 1:
        return False

    # Helper function to generate all primes up to n using Sieve of Eratosthenes
    def primes_up_to(n):
        sieve = [True] * (n+1)
        sieve[0:2] = [False, False]
        for i in range(2, int(n**0.5)+1):
            if sieve[i]:
                for j in range(i*i, n+1, i):
                    sieve[j] = False
        return [i for i, is_prime in enumerate(sieve) if is_prime]

    # Since a < 100, the largest possible prime factor is less than 100
    primes = primes_up_to(a)

    # Try all combinations of three primes (with repetition)
    for i in range(len(primes)):
        for j in range(len(primes)):
            for k in range(len(primes)):
                if primes[i] * primes[j] * primes[k] == a:
                    return True
    return False
```