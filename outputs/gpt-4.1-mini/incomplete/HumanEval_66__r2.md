```python
def digitSum(s):
    # ASSUMPTION: The input s is a string.
    # ASSUMPTION: If s is empty, return 0 as specified.
    return sum(ord(char) for char in s)
```