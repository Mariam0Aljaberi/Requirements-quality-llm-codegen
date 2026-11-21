```python
def fruit_distribution(s, n):
    # ASSUMPTION: The string s contains information about the number of apples and oranges in the format:
    # "apples: X, oranges: Y" (order and spacing may vary, but always includes both fruits and their counts).
    # ASSUMPTION: The total number of fruits n is the sum of apples, oranges, and mangoes.
    # ASSUMPTION: The function should return the number of mangoes as an integer.
    # ASSUMPTION: If apples or oranges are missing from the string, their count is considered 0.
    # ASSUMPTION: The string s does not contain information about mangoes.

    import re

    # Find the number of apples
    apples_match = re.search(r'apples\s*:\s*(\d+)', s, re.IGNORECASE)
    apples = int(apples_match.group(1)) if apples_match else 0

    # Find the number of oranges
    oranges_match = re.search(r'oranges\s*:\s*(\d+)', s, re.IGNORECASE)
    oranges = int(oranges_match.group(1)) if oranges_match else 0

    # Calculate mangoes
    mangoes = n - apples - oranges
    return mangoes
```