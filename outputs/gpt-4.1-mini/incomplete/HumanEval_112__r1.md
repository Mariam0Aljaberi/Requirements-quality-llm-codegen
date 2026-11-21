```python
def reverse_delete(s, c):
    # ASSUMPTION: The function is case-sensitive, i.e., 'a' and 'A' are different characters.
    # ASSUMPTION: Characters in c are all to be removed wherever they appear in s.
    # ASSUMPTION: An empty string after removal counts as a palindrome.
    
    chars_to_remove = set(c)
    filtered = [ch for ch in s if ch not in chars_to_remove]
    return filtered == filtered[::-1]
```