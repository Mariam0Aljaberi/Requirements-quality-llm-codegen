```python
def is_multiply_prime(a):
    # ASSUMPTION: For a <= 1, return False as per requirement.
    # ASSUMPTION: "Exactly three prime numbers counted with multiplicity" means a = p * q * r, where p, q, r are primes (possibly equal).
    # ASSUMPTION: a < 100 as per requirement.
    # ASSUMPTION: Only standard library is allowed.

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

    primes = primes_up_to(a)

    # Try all combinations of three primes (with multiplicity)
    for i in range(len(primes)):
        p = primes[i]
        for j in range(i, len(primes)):
            q = primes[j]
            for k in range(j, len(primes)):
                r = primes[k]
                if p * q * r == a:
                    return True
                if p * q * r > a:
                    break  # No need to check further as primes are increasing
    return False
```