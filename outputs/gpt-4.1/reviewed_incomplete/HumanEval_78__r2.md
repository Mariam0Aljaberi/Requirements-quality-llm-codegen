```python
def hex_key(num):
    # ASSUMPTION: Only uppercase A-F are counted as valid hex letters, lowercase a-f are ignored.
    # ASSUMPTION: Only characters '0'-'9' and 'A'-'F' are counted.
    # ASSUMPTION: Any other character (including lowercase letters and symbols) is ignored.
    # ASSUMPTION: If num is empty, return 0.
    count = 0
    for c in num:
        if ('0' <= c <= '9') or ('A' <= c <= 'F'):
            count += 1
    return count
```