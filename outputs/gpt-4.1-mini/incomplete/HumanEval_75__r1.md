```python
def is_multiply_prime(a):
    # ASSUMPTION: For a <= 1, return False as specified.
    # ASSUMPTION: Since a < 100, we can use a simple prime check and trial division.
    # ASSUMPTION: 1 is not considered a product of primes.
    
    if a <= 1:
        return False
    
    # Helper function to check if a number is prime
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
    
    # If a is prime itself, it is a product of primes (just one prime)
    if is_prime(a):
        return True
    
    # Try to factor a into primes by trial division
    temp = a
    for i in range(2, a + 1):
        while temp % i == 0:
            if not is_prime(i):
                return False
            temp //= i
        if temp == 1:
            return True
    
    return False
```