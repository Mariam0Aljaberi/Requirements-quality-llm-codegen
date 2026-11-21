```python
def digitSum(s):
    # ASSUMPTION: Only uppercase English letters A-Z (ASCII 65-90) are considered.
    # ASSUMPTION: All other characters, including lowercase letters, digits, punctuation, whitespace, and non-English letters, are ignored.
    # ASSUMPTION: If no uppercase English letters are found, return 0.
    return sum(ord(c) for c in s if 'A' <= c <= 'Z')
```