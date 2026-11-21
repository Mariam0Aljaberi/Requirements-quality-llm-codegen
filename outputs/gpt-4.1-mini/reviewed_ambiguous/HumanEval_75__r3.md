```python
def is_multiply_prime(a):
    # ASSUMPTION: a must be an integer, otherwise raise TypeError.
    # ASSUMPTION: a must be less than 100, otherwise raise ValueError.
    # ASSUMPTION: For a <= 1, return False.
    # ASSUMPTION: "three prime numbers" can be the same prime repeated.
    # ASSUMPTION: Use only primes less than 100 since a < 100.
    
    if not isinstance(a, int):
        raise TypeError("Input must be an integer")
    if a >= 100:
        raise ValueError("Input must be less than 100")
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

    # Generate all primes less than 100
    primes = [p for p in range(2, 100) if is_prime(p)]

    # Check all combinations of three primes (with repetition)
    # Since order doesn't matter, we can do nested loops with i <= j <= k
    for i in range(len(primes)):
        p1 = primes[i]
        if p1 ** 3 > a:
            # Since p1 <= p2 <= p3, product will only get bigger
            break
        for j in range(i, len(primes)):
            p2 = primes[j]
            if p1 * (p2 ** 2) > a:
                break
            for k in range(j, len(primes)):
                p3 = primes[k]
                product = p1 * p2 * p3
                if product == a:
                    return True
                if product > a:
                    break
    return False
```