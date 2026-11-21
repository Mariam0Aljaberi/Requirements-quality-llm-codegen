```python
def is_multiply_prime(a):
    # ASSUMPTION: a must be an integer, otherwise raise TypeError.
    # ASSUMPTION: a must be less than 100, otherwise raise ValueError.
    # ASSUMPTION: For a <= 1, return False.
    # ASSUMPTION: "three prime numbers" means primes can be repeated.
    # ASSUMPTION: Use only standard library.
    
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

    # Generate all primes less than 100 (since a < 100, primes > a can't be factors)
    primes = [p for p in range(2, 100) if is_prime(p)]

    # Check all combinations of three primes (with repetition)
    # Since order doesn't matter, we can do nested loops with indices i <= j <= k
    for i in range(len(primes)):
        p1 = primes[i]
        if p1 * p1 * p1 > a:
            # Since p1 <= p2 <= p3, if p1^3 > a, no need to continue with larger primes for p1
            break
        for j in range(i, len(primes)):
            p2 = primes[j]
            if p1 * p2 * p2 > a:
                # Similarly, if p1 * p2^2 > a, no need to continue with larger p3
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