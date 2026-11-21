```python
def fruit_distribution(s, n):
    # ASSUMPTION: The input string s is always exactly in the form '<a> apples and <b> oranges'
    # ASSUMPTION: <a> and <b> are non-negative integers and fit in standard int range
    # ASSUMPTION: n is an integer >= 0 and represents total fruits (apples + oranges + mangoes)
    # ASSUMPTION: The number of mangoes is n - (a + b), and if this is negative, return 0 (no negative mangoes)
    
    parts = s.split()
    a = int(parts[0])
    b = int(parts[3])
    mangoes = n - (a + b)
    return mangoes if mangoes >= 0 else 0
```