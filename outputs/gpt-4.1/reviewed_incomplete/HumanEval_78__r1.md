```python
def hex_key(num):
    # ASSUMPTION: Only characters '0'-'9' and uppercase 'A'-'F' are counted as hexadecimal digits.
    # ASSUMPTION: Lowercase 'a'-'f' are NOT counted.
    # ASSUMPTION: Any other character (including spaces, punctuation, etc.) is NOT counted.
    # ASSUMPTION: If num is empty, return 0.
    count = 0
    for c in num:
        if ('0' <= c <= '9') or ('A' <= c <= 'F'):
            count += 1
    return count
```