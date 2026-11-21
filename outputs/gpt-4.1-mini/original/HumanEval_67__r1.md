```python
def fruit_distribution(s, n):
    # ASSUMPTION: The input string s contains two integers separated by space or comma or any non-digit character(s),
    # representing the number of apples and oranges respectively.
    # ASSUMPTION: The order is apples first, then oranges.
    # ASSUMPTION: The total number of fruits n is an integer >= sum of apples and oranges.
    # ASSUMPTION: If the sum of apples and oranges is greater than n, return 0 (no negative mango count).
    
    import re
    
    # Extract all integers from the string s
    numbers = list(map(int, re.findall(r'\d+', s)))
    
    # If less than two numbers found, assume missing values as 0
    apples = numbers[0] if len(numbers) > 0 else 0
    oranges = numbers[1] if len(numbers) > 1 else 0
    
    mangoes = n - (apples + oranges)
    return mangoes if mangoes >= 0 else 0
```