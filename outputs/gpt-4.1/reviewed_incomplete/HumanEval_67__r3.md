```python
def fruit_distribution(s, n):
    # ASSUMPTION: The input string s is always in the format '<a> apples and <b> oranges'
    # ASSUMPTION: <a> and <b> are non-negative integers (can be zero)
    # ASSUMPTION: The function should raise ValueError if the calculated mango count is negative

    import re

    # Use regex to extract the numbers for apples and oranges
    match = re.match(r'^\s*(\d+)\s+apples\s+and\s+(\d+)\s+oranges\s*$', s)
    if not match:
        raise ValueError("Input string is not in the correct format.")

    apples = int(match.group(1))
    oranges = int(match.group(2))

    mangoes = n - apples - oranges

    if mangoes < 0:
        raise ValueError("The apple and orange counts are not correct.")

    return mangoes
```