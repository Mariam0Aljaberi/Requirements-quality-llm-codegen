```python
def digitSum(s):
    # ASSUMPTION: "upper characters" means uppercase alphabetic characters (A-Z).
    # ASSUMPTION: If the string is empty or has no uppercase letters, return 0.
    return sum(ord(c) for c in s if c.isupper())
```