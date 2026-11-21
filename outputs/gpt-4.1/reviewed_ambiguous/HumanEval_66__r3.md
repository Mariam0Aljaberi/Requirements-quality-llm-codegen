```python
def digitSum(s):
    # ASSUMPTION: Only uppercase English letters 'A'-'Z' (ASCII 65-90) are considered.
    # ASSUMPTION: All other characters, including lowercase, digits, punctuation, whitespace, and non-English letters, are ignored.
    # ASSUMPTION: If s is empty or contains no uppercase English letters, return 0.
    return sum(ord(c) for c in s if 'A' <= c <= 'Z')
```