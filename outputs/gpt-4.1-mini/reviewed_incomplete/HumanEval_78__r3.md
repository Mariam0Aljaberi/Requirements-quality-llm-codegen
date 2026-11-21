```python
def hex_key(num):
    # ASSUMPTION: Only characters '0'-'9' and uppercase 'A'-'F' count as hexadecimal digits.
    # ASSUMPTION: Lowercase letters and any other characters are ignored.
    # ASSUMPTION: If num is empty, return 0.
    count = 0
    for ch in num:
        if ('0' <= ch <= '9') or ('A' <= ch <= 'F'):
            count += 1
    return count
```