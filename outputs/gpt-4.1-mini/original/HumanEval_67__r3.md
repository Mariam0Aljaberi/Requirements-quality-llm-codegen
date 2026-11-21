```python
def fruit_distribution(s, n):
    # ASSUMPTION: The input string s contains two integers separated by space or comma representing the number of apples and oranges respectively.
    # ASSUMPTION: The order in the string s is always apples first, then oranges.
    # ASSUMPTION: The total number of fruits n is always greater than or equal to the sum of apples and oranges.
    # ASSUMPTION: If the sum of apples and oranges is greater than n, return 0 as mango count (no negative fruits).
    
    # Remove any commas and split by whitespace
    parts = s.replace(',', ' ').split()
    apples = int(parts[0])
    oranges = int(parts[1])
    mangoes = n - (apples + oranges)
    return mangoes if mangoes >= 0 else 0
```