```python
def hex_key(num):
    # ASSUMPTION: Only characters '0'-'9' and 'A'-'F' are considered valid hexadecimal digits.
    # ASSUMPTION: The input string may be empty; in that case, return 0.
    # ASSUMPTION: The input string contains only uppercase letters as per the requirement.
    hex_digits = set('0123456789ABCDEF')
    return sum(1 for c in num if c in hex_digits)
```