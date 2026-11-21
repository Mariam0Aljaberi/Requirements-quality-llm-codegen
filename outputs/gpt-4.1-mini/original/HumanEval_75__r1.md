```python
def is_multiply_prime(a):
    # ASSUMPTION: "multiplication of 3 prime numbers" means a = p * q * r where p, q, r are primes (not necessarily distinct).
    # ASSUMPTION: a is a positive integer less than 100.
    # ASSUMPTION: 1 is not considered a prime number.
    
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5) + 1):
            if n % i == 0:
                return False
        return True
    
    # Generate all primes less than 100 (since a < 100)
    primes = [x for x in range(2, 100) if is_prime(x)]
    
    # Check all combinations of three primes (with repetition allowed)
    for i in primes:
        for j in primes:
            for k in primes:
                if i * j * k == a:
                    return True
    return False
```