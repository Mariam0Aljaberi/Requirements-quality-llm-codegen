```python
def reverse_delete(s, c):
    # ASSUMPTION: The function treats s and c as strings; if c is empty, s is unchanged.
    # ASSUMPTION: The removal is case-sensitive, so 'a' and 'A' are different.
    # ASSUMPTION: The order of characters in s is preserved after removal.
    # ASSUMPTION: An empty string is considered a palindrome.
    # ASSUMPTION: The function returns a tuple (result, is_palindrome) as specified.

    if not c:
        result = s
    else:
        remove_set = set(c)
        result = ''.join(ch for ch in s if ch not in remove_set)
    is_palindrome = result == result[::-1]
    return (result, is_palindrome)
```