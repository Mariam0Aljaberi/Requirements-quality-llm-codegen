```python
def digitSum(s):
    # ASSUMPTION: The "value" of an uppercase letter A-Z is its position in the alphabet (A=1, B=2, ..., Z=26).
    # ASSUMPTION: Only uppercase English letters (A-Z) are considered; all other characters are ignored.
    return sum(ord(c) - ord('A') + 1 for c in s if 'A' <= c <= 'Z')
```