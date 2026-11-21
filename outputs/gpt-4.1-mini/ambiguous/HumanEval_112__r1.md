```python
def reverse_delete(s, c):
    # ASSUMPTION: c is a string containing characters to remove from s.
    # ASSUMPTION: Remove all occurrences of each character in c from s.
    # ASSUMPTION: Case-sensitive removal.
    chars_to_remove = set(c)
    result = ''.join(ch for ch in s if ch not in chars_to_remove)
    is_palindrome = (result == result[::-1])
    return (result, is_palindrome)
```