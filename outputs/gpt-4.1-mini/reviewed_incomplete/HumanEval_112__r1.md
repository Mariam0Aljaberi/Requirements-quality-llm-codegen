```python
def reverse_delete(s, c):
    # ASSUMPTION: If s or c is empty, handle normally (removing no characters if c is empty).
    # ASSUMPTION: Case-sensitive removal means characters must match exactly in case.
    # ASSUMPTION: An empty result string is considered a palindrome.
    chars_to_remove = set(c)
    result = ''.join(ch for ch in s if ch not in chars_to_remove)
    is_palindrome = (result == result[::-1])
    return (result, is_palindrome)
```