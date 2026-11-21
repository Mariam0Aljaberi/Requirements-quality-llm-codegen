```python
def is_multiply_prime(a):
    # ASSUMPTION: "multiplication of 3 prime numbers" means a = p * q * r where p, q, r are primes (not necessarily distinct).
    # ASSUMPTION: a is a positive integer less than 100.
    # ASSUMPTION: 1 is not considered a prime number.
    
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
    
    # Generate all primes less than 100 (since a < 100, primes > a are irrelevant)
    primes = [x for x in range(2, 100) if is_prime(x)]
    
    # Check all combinations of three primes (with repetition allowed) whose product equals a
    for i in primes:
        if i > a:
            break
        for j in primes:
            if i * j > a:
                break
            for k in primes:
                product = i * j * k
                if product > a:
                    break
                if product == a:
                    return True
    return False
```