```python
def digitSum(s):
    # ASSUMPTION: s is a string; if empty, return 0 as specified.
    # ASSUMPTION: sum of ASCII codes means sum of ord(c) for each character c in s.
    return sum(ord(c) for c in s)
```