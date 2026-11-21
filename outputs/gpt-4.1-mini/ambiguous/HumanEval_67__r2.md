```python
def fruit_distribution(s, n):
    # ASSUMPTION: The input string s is always exactly in the form '<a> apples and <b> oranges'
    # ASSUMPTION: <a> and <b> are non-negative integers and fit in standard int range
    # ASSUMPTION: n is the total count of fruits (apples + oranges + mangoes)
    # ASSUMPTION: The number of mangoes is n - (a + b), and this will not be negative
    
    parts = s.split()
    a = int(parts[0])
    b = int(parts[4])
    mangoes = n - (a + b)
    return mangoes
```