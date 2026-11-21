```python
def digitSum(s):
    # ASSUMPTION: "upper characters" refers to uppercase alphabetic characters (A-Z) only.
    # ASSUMPTION: If there are no uppercase letters, the sum should be 0.
    return sum(ord(c) for c in s if c.isupper())
```