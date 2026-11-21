```python
def reverse_delete(s, c):
    # ASSUMPTION: c is a string containing characters to remove from s.
    # ASSUMPTION: All occurrences of each character in c should be removed from s.
    # ASSUMPTION: The comparison for palindrome is case-sensitive.
    # ASSUMPTION: An empty string after removal counts as a palindrome.
    
    chars_to_remove = set(c)
    result = ''.join(ch for ch in s if ch not in chars_to_remove)
    is_palindrome = (result == result[::-1])
    return (result, is_palindrome)
```