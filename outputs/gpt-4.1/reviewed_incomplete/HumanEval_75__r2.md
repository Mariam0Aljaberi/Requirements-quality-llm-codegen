```python
def is_multiply_prime(a):
    # ASSUMPTION: "Exactly three prime numbers" means the number must have exactly three prime factors (counted with multiplicity), e.g., 2*2*3=12 is valid.
    # ASSUMPTION: If a is not an integer or a >= 100, raise ValueError as per requirement.
    # ASSUMPTION: If a <= 1, return False as per requirement.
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

    primes = primes_up_to(a)
    count = 0
    n = a
    for p in primes:
        while n % p == 0:
            n //= p
            count += 1
            if count > 3:
                return False
    if n != 1:
        # n has a prime factor greater than sqrt(a), but since a < 100, this can only happen if n itself is prime
        count += 1
        n = 1
    return count == 3 and n == 1
```