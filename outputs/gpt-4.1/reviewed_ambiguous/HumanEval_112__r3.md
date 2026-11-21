```python
def reverse_delete(s, c):
    # ASSUMPTION: If c is empty, s is unchanged as per requirement.
    # ASSUMPTION: The match is case-sensitive, so 'a' and 'A' are different.
    # ASSUMPTION: If result is empty, it is considered a palindrome (as per requirement).
    if not c:
        result = s
    else:
        chars_to_remove = set(c)
        result = ''.join(ch for ch in s if ch not in chars_to_remove)
    is_palindrome = result == result[::-1]
    return (result, is_palindrome)
```