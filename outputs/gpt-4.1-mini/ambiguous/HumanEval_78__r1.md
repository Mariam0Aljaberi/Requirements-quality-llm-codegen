```python
def hex_key(num):
    # ASSUMPTION: The input string num contains only digit characters ('0'-'9') or is empty.
    # ASSUMPTION: Only decimal digits are considered; no letters or other characters.
    # ASSUMPTION: Prime digits are 2, 3, 5, and 7.
    if not num:
        return 0
    prime_digits = {'2', '3', '5', '7'}
    return sum(1 for ch in num if ch in prime_digits)
```