```python
def fruit_distribution(s, n):
    # ASSUMPTION: The string s must exactly match the format '<a> apples and <b> oranges'
    # ASSUMPTION: <a> and <b> are non-negative integers without leading zeros (except for '0')
    # ASSUMPTION: There is exactly one space between each word and number
    # ASSUMPTION: If s does not match the format, raise ValueError
    # ASSUMPTION: If n < (a + b), return 0
    # ASSUMPTION: Return the number of mangoes as a non-negative integer

    import re

    pattern = r'^(0|[1-9][0-9]*) apples and (0|[1-9][0-9]*) oranges$'
    match = re.fullmatch(pattern, s)
    if not match:
        raise ValueError("Input string does not match the required format.")

    a = int(match.group(1))
    b = int(match.group(2))

    total_fruits = a + b
    if n < total_fruits:
        return 0

    return n - total_fruits
```