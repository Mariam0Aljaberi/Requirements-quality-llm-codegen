```python
def reverse_delete(s, c):
    # ASSUMPTION: The removal of characters is case-sensitive (i.e., 'A' and 'a' are different).
    # ASSUMPTION: All characters in c are to be removed from s, regardless of duplicates in c.
    # ASSUMPTION: The function returns a tuple (remaining_string, is_palindrome) as implied by the requirement to "check" and not just return True/False.
    # ASSUMPTION: An empty string after removal is considered a palindrome (per requirement).
    
    chars_to_remove = set(c)
    remaining = ''.join(ch for ch in s if ch not in chars_to_remove)
    is_palindrome = remaining == remaining[::-1]
    return (remaining, is_palindrome)
```