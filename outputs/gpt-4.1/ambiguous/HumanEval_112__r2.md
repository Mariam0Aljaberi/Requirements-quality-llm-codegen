```python
def reverse_delete(s, c):
    # ASSUMPTION: Removal of c from s is case-sensitive.
    # ASSUMPTION: All occurrences of c are removed, not just the first.
    # ASSUMPTION: If c is an empty string, nothing is removed from s.
    # ASSUMPTION: Palindrome check is case-sensitive and includes all characters.
    if c == "":
        result = s
    else:
        result = ''.join(ch for ch in s if ch != c)
    is_palindrome = result == result[::-1]
    return (result, is_palindrome)
```