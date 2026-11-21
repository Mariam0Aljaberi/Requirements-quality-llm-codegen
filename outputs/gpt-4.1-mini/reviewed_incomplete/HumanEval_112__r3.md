```python
def reverse_delete(s, c):
    # ASSUMPTION: The function is case-sensitive as stated, so characters are removed only if they exactly match in case.
    # ASSUMPTION: An empty result string is considered a palindrome.
    chars_to_remove = set(c)
    result = ''.join(ch for ch in s if ch not in chars_to_remove)
    is_palindrome = (result == result[::-1])
    return (result, is_palindrome)
```