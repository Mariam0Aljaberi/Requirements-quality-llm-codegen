```python
def reverse_delete(s, c):
    # ASSUMPTION: If c is empty, s is unchanged.
    # ASSUMPTION: The match is case-sensitive.
    # ASSUMPTION: An empty result is considered a palindrome.
    chars_to_remove = set(c)
    result = ''.join(ch for ch in s if ch not in chars_to_remove)
    is_palindrome = (result == result[::-1])
    return (result, is_palindrome)
```