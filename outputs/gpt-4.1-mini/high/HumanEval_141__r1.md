```python
def file_name_check(file_name):
    # ASSUMPTION: Accented letters count as alphabetic letters, so use str.isalpha() which supports Unicode letters.
    # ASSUMPTION: The dot '.' must appear exactly once, splitting the file name into two parts.
    # ASSUMPTION: The part before the dot must be non-empty and start with an alphabetic letter.
    # ASSUMPTION: The part after the dot must be exactly one of 'txt', 'exe', or 'dll' (case-sensitive).
    # ASSUMPTION: Digit characters are '0'-'9' only.
    
    if file_name.count('.') != 1:
        return 'No'
    
    before_dot, after_dot = file_name.split('.', 1)
    
    if not before_dot:
        return 'No'
    
    if not before_dot[0].isalpha():
        return 'No'
    
    if after_dot not in ('txt', 'exe', 'dll'):
        return 'No'
    
    digit_count = sum(c.isdigit() for c in file_name)
    if digit_count > 3:
        return 'No'
    
    return 'Yes'
```