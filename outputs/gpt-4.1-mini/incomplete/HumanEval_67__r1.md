```python
def fruit_distribution(s, n):
    # ASSUMPTION: The string s contains only the names of fruits separated by spaces.
    # ASSUMPTION: The fruits mentioned in s are only 'apple', 'orange', and 'mango' (case-insensitive).
    # ASSUMPTION: The total number of fruits in the basket is n, which equals the total count of fruits in s.
    # ASSUMPTION: The function should count how many times 'mango' appears in s and return that count.
    # ASSUMPTION: If the count of fruits in s does not match n, still return the count of mangoes found.
    
    fruits = s.lower().split()
    mango_count = fruits.count('mango')
    return mango_count
```