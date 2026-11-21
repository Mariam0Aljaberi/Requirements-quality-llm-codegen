```python
def digitSum(s):
    # ASSUMPTION: The input s is always a string as per the requirement.
    # ASSUMPTION: If s is empty, return 0 as specified.
    return sum(ord(c) for c in s)
```