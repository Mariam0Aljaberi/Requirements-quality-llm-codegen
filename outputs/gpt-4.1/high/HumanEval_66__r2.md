```python
def digitSum(s):
    # ASSUMPTION: Only uppercase English letters 'A'-'Z' are considered.
    # ASSUMPTION: If s is empty or contains no uppercase letters, return 0.
    return sum(ord(c) for c in s if 'A' <= c <= 'Z')
```