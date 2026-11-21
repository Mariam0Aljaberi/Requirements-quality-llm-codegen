```python
def reverse_delete(s, c):
    # ASSUMPTION: Case-sensitive removal means characters in c are removed exactly as they appear, no case conversion.
    # ASSUMPTION: An empty result string is considered a palindrome.
    chars_to_remove = set(c)
    result = ''.join(ch for ch in s if ch not in chars_to_remove)
    is_palindrome = (result == result[::-1])
    return (result, is_palindrome)
```