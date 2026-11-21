```python
def fruit_distribution(s, n):
    # ASSUMPTION: The string s contains numbers for apples and oranges, possibly with words, e.g., "5 apples and 6 oranges"
    # ASSUMPTION: The integer n is the total number of fruits (apples + oranges + mangoes)
    # ASSUMPTION: The function should extract all numbers from s and sum them to get the total apples and oranges
    # ASSUMPTION: The number of mangoes is n minus the sum of apples and oranges
    # ASSUMPTION: If the sum of apples and oranges is greater than n, return 0 (no negative mangoes)
    import re
    numbers = re.findall(r'\d+', s)
    apples_oranges = sum(int(num) for num in numbers)
    mangoes = n - apples_oranges
    if mangoes < 0:
        return 0
    return mangoes
```