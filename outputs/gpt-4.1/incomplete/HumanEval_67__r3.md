```python
def fruit_distribution(s, n):
    # ASSUMPTION: The string s contains information about the number of apples and oranges in the format:
    # "apples: X, oranges: Y" (order and spacing may vary, but always includes both fruits and their counts).
    # ASSUMPTION: The counts for apples and oranges are non-negative integers.
    # ASSUMPTION: The total number of fruits n is greater than or equal to the sum of apples and oranges.
    # ASSUMPTION: The number of mangoes is calculated as n - (apples + oranges).
    # ASSUMPTION: If apples or oranges are missing from the string, their count is assumed to be 0.

    import re

    # Find all fruit counts in the string
    apples = 0
    oranges = 0

    # Search for apples count
    match_apples = re.search(r'apples\s*:\s*(\d+)', s, re.IGNORECASE)
    if match_apples:
        apples = int(match_apples.group(1))

    # Search for oranges count
    match_oranges = re.search(r'oranges\s*:\s*(\d+)', s, re.IGNORECASE)
    if match_oranges:
        oranges = int(match_oranges.group(1))

    mangoes = n - (apples + oranges)
    return mangoes
```