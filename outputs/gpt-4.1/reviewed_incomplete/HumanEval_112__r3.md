```python
def reverse_delete(s, c):
    # ASSUMPTION: Removal is case-sensitive, so 'a' and 'A' are treated as different characters.
    # ASSUMPTION: If c is empty, no characters are removed from s.
    # ASSUMPTION: If s is empty, result is empty and is_palindrome is True.
    # ASSUMPTION: An empty string is considered a palindrome.
    chars_to_remove = set(c)
    result = ''.join(ch for ch in s if ch not in chars_to_remove)
    is_palindrome = result == result[::-1]
    return (result, is_palindrome)
```