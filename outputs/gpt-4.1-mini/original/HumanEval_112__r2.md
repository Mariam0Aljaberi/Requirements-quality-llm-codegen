```python
def reverse_delete(s, c):
    # ASSUMPTION: Characters in c are to be removed from s regardless of case sensitivity (case-sensitive removal).
    # ASSUMPTION: If the resulting string is empty, it is considered a palindrome.
    filtered = ''.join(ch for ch in s if ch not in c)
    is_palindrome = filtered == filtered[::-1]
    return (filtered, is_palindrome)
```