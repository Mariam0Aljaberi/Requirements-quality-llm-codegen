```python
def is_multiply_prime(a):
    # ASSUMPTION: a must be an integer, otherwise raise TypeError.
    # ASSUMPTION: a must be less than 100, otherwise raise ValueError.
    # ASSUMPTION: For a <= 1, return False.
    # ASSUMPTION: "three prime numbers" means three primes whose product equals a,
    #              primes can be repeated.
    # ASSUMPTION: 2 is the smallest prime.
    
    if not isinstance(a, int):
        raise TypeError("Input must be an integer")
    if a >= 100:
        raise ValueError("Input must be less than 100")
    if a <= 1:
        return False

    # Helper function to check if a number is prime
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
    primes = [p for p in range(2, 100) if is_prime(p)]

    # Check all combinations of three primes (with repetition)
    # Since order doesn't matter, we can do nested loops with i <= j <= k to avoid duplicates
    for i in range(len(primes)):
        p1 = primes[i]
        if p1 * p1 * p1 > a:
            # Since primes are sorted ascending, no need to continue if cube of p1 > a
            break
        for j in range(i, len(primes)):
            p2 = primes[j]
            if p1 * p2 * p2 > a:
                # similarly prune inner loop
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