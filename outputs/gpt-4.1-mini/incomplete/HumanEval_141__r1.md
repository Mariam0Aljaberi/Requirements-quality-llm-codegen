```python
def file_name_check(file_name):
    # ASSUMPTION: The input file_name is a non-empty string.
    # ASSUMPTION: Accented letters count as alphabetic letters, so str.isalpha() suffices.
    # ASSUMPTION: The check for exactly one dot means exactly one '.' character anywhere in the string.
    # ASSUMPTION: The part before the dot must have at least one character and its first character must be alphabetic.
    # ASSUMPTION: The part after the dot must be exactly one of 'txt', 'exe', or 'dll' (case-sensitive).
    
    if file_name.count('.') != 1:
        return 'No'
    
    before, after = file_name.split('.', 1)
    
    if not before:
        return 'No'
    
    if not before[0].isalpha():
        return 'No'
    
    if after not in ('txt', 'exe', 'dll'):
        return 'No'
    
    return 'Yes'
```