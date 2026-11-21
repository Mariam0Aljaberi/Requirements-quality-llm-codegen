```python
def reverse_delete(s, c):
    # ASSUMPTION: The comparison is case-sensitive (i.e., 'A' != 'a').
    # ASSUMPTION: All characters in c are to be deleted from s, wherever they appear.
    # ASSUMPTION: If the result string is empty, it is considered a palindrome (since empty string reads the same forwards and backwards).
    # ASSUMPTION: The function returns a tuple: (result_string, is_palindrome_boolean)
    
    chars_to_delete = set(c)
    result = ''.join(ch for ch in s if ch not in chars_to_delete)
    is_palindrome = result == result[::-1]
    return (result, is_palindrome)
```