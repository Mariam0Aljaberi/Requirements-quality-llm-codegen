```python
def digitSum(s):
    # ASSUMPTION: Only uppercase English letters A-Z (ASCII 65-90) contribute to the sum.
    # ASSUMPTION: All other characters, including lowercase letters, digits, punctuation, and whitespace, contribute 0.
    # ASSUMPTION: If s is empty or contains no uppercase letters, return 0.
    return sum(ord(c) for c in s if 'A' <= c <= 'Z')
```