```python
def digitSum(s):
    # ASSUMPTION: The value of each uppercase letter A-Z is its position in the alphabet (A=1, B=2, ..., Z=26).
    total = 0
    for char in s:
        if 'A' <= char <= 'Z':
            total += ord(char) - ord('A') + 1
    return total
```