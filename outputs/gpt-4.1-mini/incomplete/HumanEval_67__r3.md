```python
def fruit_distribution(s, n):
    # ASSUMPTION: The string s contains the counts of apples and oranges in the format "apples,oranges"
    # ASSUMPTION: Both apples and oranges counts are integers and separated by a comma with no extra spaces
    # ASSUMPTION: The total number of fruits n is the sum of apples, oranges, and mangoes
    # ASSUMPTION: The number of mangoes is n - (apples + oranges)
    apples_str, oranges_str = s.split(',')
    apples = int(apples_str)
    oranges = int(oranges_str)
    mangoes = n - (apples + oranges)
    return mangoes
```