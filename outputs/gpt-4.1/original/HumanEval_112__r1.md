```python
def reverse_delete(s, c):
    # ASSUMPTION: The function is case-sensitive (i.e., 'A' and 'a' are considered different characters).
    # ASSUMPTION: All characters in c are to be deleted from s, wherever they appear.
    # ASSUMPTION: If c is empty, no characters are deleted.
    # ASSUMPTION: If s is empty, the result string is empty and is considered a palindrome (True).
    # ASSUMPTION: The function returns a tuple: (result_string, is_palindrome_boolean).
    
    chars_to_delete = set(c)
    result = ''.join(ch for ch in s if ch not in chars_to_delete)
    is_palindrome = result == result[::-1]
    return (result, is_palindrome)
```