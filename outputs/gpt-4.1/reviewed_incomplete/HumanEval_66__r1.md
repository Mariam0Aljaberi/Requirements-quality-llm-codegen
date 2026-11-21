```python
def digitSum(s):
    # ASSUMPTION: Only uppercase English letters 'A'-'Z' (ASCII 65-90) are counted.
    # ASSUMPTION: All other characters, including accented uppercase letters, are ignored.
    return sum(ord(c) for c in s if 'A' <= c <= 'Z')
```