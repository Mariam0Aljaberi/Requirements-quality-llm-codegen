```python
def file_name_check(file_name):
    # ASSUMPTION: The function treats accented letters as alphabetic letters using str.isalpha().
    # ASSUMPTION: The file_name is a non-empty string.
    # ASSUMPTION: Only exactly one dot '.' is allowed anywhere in the string.
    # ASSUMPTION: The extension check is case-sensitive and must be exactly 'txt', 'exe', or 'dll'.
    
    if file_name.count('.') != 1:
        return 'No'
    
    before_dot, after_dot = file_name.split('.', 1)
    
    if not before_dot:
        return 'No'
    
    if not before_dot[0].isalpha():
        return 'No'
    
    if after_dot not in ('txt', 'exe', 'dll'):
        return 'No'
    
    return 'Yes'
```