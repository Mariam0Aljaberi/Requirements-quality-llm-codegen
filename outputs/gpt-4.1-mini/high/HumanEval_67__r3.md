```python
def fruit_distribution(s, n):
    # ASSUMPTION: The input string s is always exactly in the form '<a> apples and <b> oranges'
    # ASSUMPTION: <a> and <b> are non-negative integers and can be parsed directly from the string
    # ASSUMPTION: The total number n is always >= a + b, so the result (mangoes) is non-negative
    
    parts = s.split()
    a = int(parts[0])
    b = int(parts[3])
    return n - a - b
```