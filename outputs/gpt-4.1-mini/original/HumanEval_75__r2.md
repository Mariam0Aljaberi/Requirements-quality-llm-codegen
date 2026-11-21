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
    
    # Generate all primes less than 100 (since a < 100)
    primes = [x for x in range(2, 100) if is_prime(x)]
    
    # Check all combinations of three primes (with repetition allowed)
    # Since order doesn't matter, we can use three nested loops with indices i <= j <= k
    for i in range(len(primes)):
        p = primes[i]
        if p > a:
            break
        for j in range(i, len(primes)):
            q = primes[j]
            if p * q > a:
                break
            for k in range(j, len(primes)):
                r = primes[k]
                product = p * q * r
                if product == a:
                    return True
                if product > a:
                    break
    return False
```