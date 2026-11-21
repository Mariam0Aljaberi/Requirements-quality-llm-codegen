```python
def digitSum(s):
    # ASSUMPTION: "upper characters" refers to uppercase alphabetic characters (A-Z).
    # ASSUMPTION: Non-uppercase characters are ignored.
    return sum(ord(c) for c in s if c.isupper())
```