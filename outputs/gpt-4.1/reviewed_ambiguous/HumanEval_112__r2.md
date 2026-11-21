```python
def reverse_delete(s, c):
    # ASSUMPTION: The function treats s and c as strings; if c is empty, s is unchanged.
    # ASSUMPTION: The removal is case-sensitive, so 'a' and 'A' are different.
    # ASSUMPTION: The result is a tuple (result, is_palindrome), where is_palindrome is True if result is a palindrome (including empty string).
    # ASSUMPTION: Only characters present in c are removed from s; all other characters remain in their original order.

    if not c:
        result = s
    else:
        remove_set = set(c)
        result = ''.join(ch for ch in s if ch not in remove_set)
    is_palindrome = result == result[::-1]
    return (result, is_palindrome)
```