```python
def digitSum(s):
    # ASSUMPTION: Only uppercase letters A-Z (ASCII 65 to 90) are considered.
    # ASSUMPTION: If no uppercase letters are found, return 0.
    total = 0
    for char in s:
        if 'A' <= char <= 'Z':
            total += ord(char)
    return total
```