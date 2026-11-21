```python
def fruit_distribution(s, n):
    # ASSUMPTION: The input string s contains two integers separated by space or comma or any non-digit character,
    # representing the number of apples and oranges respectively.
    # ASSUMPTION: The integers in s are non-negative and the total fruits n is also non-negative.
    # ASSUMPTION: The sum of apples and oranges will not exceed n.
    # Extract numbers from the string s
    import re
    numbers = list(map(int, re.findall(r'\d+', s)))
    apples = numbers[0] if len(numbers) > 0 else 0
    oranges = numbers[1] if len(numbers) > 1 else 0
    mangoes = n - (apples + oranges)
    return mangoes
```