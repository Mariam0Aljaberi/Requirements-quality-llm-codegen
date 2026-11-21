```python
def is_multiply_prime(a):
    # ASSUMPTION: "multiplication of 3 prime numbers" means a = p * q * r, where p, q, r are primes (not necessarily distinct).
    # ASSUMPTION: a < 100, as per the requirement.
    # ASSUMPTION: 1 is not considered a prime number.
    # ASSUMPTION: The order of multiplication does not matter (i.e., p, q, r can be in any order).
    # ASSUMPTION: The three primes can be the same (e.g., 2*2*2=8 is valid).
    
    def is_prime(n):
        if n < 2:
            return False
        for i in range(2, int(n**0.5)+1):
            if n % i == 0:
                return False
        return True

    primes = [i for i in range(2, a+1) if is_prime(i)]
    for i in range(len(primes)):
        p = primes[i]
        for j in range(i, len(primes)):
            q = primes[j]
            for k in range(j, len(primes)):
                r = primes[k]
                if p * q * r == a:
                    return True
    return False
```