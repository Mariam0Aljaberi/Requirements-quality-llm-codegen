```python
def digitSum(s):
    # ASSUMPTION: s is a string; if empty, return 0 as specified.
    return sum(ord(c) for c in s)
```