```python
def digitSum(s):
    # ASSUMPTION: Only uppercase ASCII letters A-Z are considered, ignoring all other characters.
    # ASSUMPTION: If no uppercase letters are found, return 0.
    return sum(ord(c) for c in s if 'A' <= c <= 'Z')
```