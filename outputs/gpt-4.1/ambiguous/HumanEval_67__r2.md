```python
def fruit_distribution(s, n):
    # ASSUMPTION: The string s is always in the exact format '<a> apples and <b> oranges'
    # ASSUMPTION: <a> and <b> are non-negative integers (can be zero)
    # ASSUMPTION: n is the total number of fruits (apples + oranges + mangoes)
    # ASSUMPTION: The number of mangoes can be negative if n < (apples + oranges)
    parts = s.split()
    apples = int(parts[0])
    oranges = int(parts[3])
    mangoes = n - (apples + oranges)
    return mangoes
```