```python
def is_multiply_prime(a):
    # ASSUMPTION: "Exactly three prime numbers" means the number must have exactly three prime factors (counted with multiplicity), i.e., a = p * q * r, where p, q, r are primes (possibly equal).
    # ASSUMPTION: If a is not an integer or a >= 100, raise ValueError as per requirement.
    # ASSUMPTION: For a <= 1, return False as per requirement.
    # ASSUMPTION: Only standard library is allowed.

    if not isinstance(a, int) or a >= 100:
        raise ValueError("Input must be an integer less than 100.")
    if a <= 1:
        return False

    # Helper function to generate primes up to n using Sieve of Eratosthenes
    def primes_up_to(n):
        sieve = [True] * (n+1)
        sieve[0:2] = [False, False]
        for i in range(2, int(n**0.5)+1):
            if sieve[i]:
                for j in range(i*i, n+1, i):
                    sieve[j] = False
        return [i for i, is_prime in enumerate(sieve) if is_prime]

    # Get all primes up to 100
    primes = primes_up_to(100)

    # Factorize a and count total number of prime factors (with multiplicity)
    n = a
    count = 0
    for p in primes:
        while n % p == 0:
            n //= p
            count += 1
        if n == 1:
            break
    # If after dividing out all primes, n > 1, then n is a prime > 100, which can't happen for a < 100
    # So, we can safely ignore that case

    return count == 3
```