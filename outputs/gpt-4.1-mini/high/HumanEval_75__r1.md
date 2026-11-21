```python
def is_multiply_prime(a):
    # ASSUMPTION: For a <= 1, return False as specified.
    # ASSUMPTION: "exactly three prime numbers counted with multiplicity" means the prime factorization of a has exactly three prime factors.
    # ASSUMPTION: a < 100 as per requirement, so no need for optimization for large numbers.
    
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
    # Factor out primes starting from 2 upwards
    for p in range(2, 100):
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