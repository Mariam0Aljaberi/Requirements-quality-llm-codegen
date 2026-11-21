```python
def reverse_delete(s, c):
    # ASSUMPTION: Characters in c are to be removed from s regardless of case sensitivity (case-sensitive removal).
    # ASSUMPTION: If s or c is empty, function should still work correctly.
    # ASSUMPTION: An empty result string counts as a palindrome.
    chars_to_remove = set(c)
    result = ''.join(ch for ch in s if ch not in chars_to_remove)
    is_palindrome = (result == result[::-1])
    return (result, is_palindrome)
```