```python
def file_name_check(file_name):
    # ASSUMPTION: Accented letters count as letters, so we use str.isalpha() which supports Unicode letters.
    # ASSUMPTION: The dot must appear exactly once and separate the file name into two non-empty parts.
    # ASSUMPTION: The part after the dot must contain only lowercase English letters a-z (no accented letters).
    # ASSUMPTION: The count of digit characters (0-9) is counted over the entire file_name string.
    
    if file_name.count('.') != 1:
        return 'No'
    
    before_dot, after_dot = file_name.split('.', 1)
    
    if not before_dot or not after_dot:
        return 'No'
    
    if not before_dot[0].isalpha():
        return 'No'
    
    # Check digits count in entire file_name
    digit_count = sum(c.isdigit() for c in file_name)
    if digit_count > 3:
        return 'No'
    
    # Check after_dot contains only lowercase English letters a-z
    if not all('a' <= c <= 'z' for c in after_dot):
        return 'No'
    
    return 'Yes'
```