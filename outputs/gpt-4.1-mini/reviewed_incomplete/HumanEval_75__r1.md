```python
def is_multiply_prime(a):
    # ASSUMPTION: "exactly three prime numbers" means the prime factorization of a has exactly three prime factors counting multiplicities.
    # ASSUMPTION: a must be an integer less than 100 and greater than 1 to be considered; otherwise return False or raise ValueError as specified.
    # ASSUMPTION: If a is not an integer or a >= 100, raise ValueError.
    # ASSUMPTION: 1 or less returns False because it cannot be factored into three primes.
    
    if not isinstance(a, int) or a >= 100:
        raise ValueError("Input must be an integer less than 100.")
    if a <= 1:
        return False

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

    count = 0
    temp = a
    # Factor out primes and count total prime factors
    for p in range(2, a + 1):
        if is_prime(p):
            while temp % p == 0:
                count += 1
                temp //= p
                if count > 3:
                    return False
            if temp == 1:
                break

    return count == 3 and temp == 1
```