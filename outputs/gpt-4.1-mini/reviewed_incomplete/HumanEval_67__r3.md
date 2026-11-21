```python
def fruit_distribution(s, n):
    # ASSUMPTION: The input string s strictly follows the format '<a> apples and <b> oranges' with single spaces as shown.
    # ASSUMPTION: <a> and <b> are non-negative integers and there are no leading zeros unless the number is zero itself.
    # ASSUMPTION: n is a non-negative integer.
    parts = s.split()
    # parts should be ['<a>', 'apples', 'and', '<b>', 'oranges']
    if len(parts) != 5 or parts[1] != 'apples' or parts[2] != 'and' or parts[4] != 'oranges':
        raise ValueError("Input string format is incorrect")
    try:
        apples = int(parts[0])
        oranges = int(parts[3])
    except ValueError:
        raise ValueError("Apple or orange count is not an integer")
    mangoes = n - apples - oranges
    if mangoes < 0:
        raise ValueError("Apple and orange counts exceed total n")
    return mangoes
```