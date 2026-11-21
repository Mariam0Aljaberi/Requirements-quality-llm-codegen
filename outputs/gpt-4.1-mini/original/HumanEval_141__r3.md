```python
def file_name_check(file_name):
    # ASSUMPTION: The file name is a non-empty string.
    # ASSUMPTION: Case sensitivity applies only to the extension check (extensions are lowercase).
    # ASSUMPTION: The dot '.' is used only once to separate the name and extension.
    # ASSUMPTION: The substring before the dot can contain any characters, but must start with a latin letter.
    # ASSUMPTION: The count of digits includes digits anywhere in the file name (both before and after the dot).
    
    # Check for exactly one dot
    if file_name.count('.') != 1:
        return 'No'
    
    name_part, ext_part = file_name.split('.', 1)
    
    # Check that name part is not empty and starts with a latin letter
    if not name_part or not name_part[0].isalpha():
        return 'No'
    
    # Check extension validity
    if ext_part not in ['txt', 'exe', 'dll']:
        return 'No'
    
    # Count digits in the entire file name
    digit_count = sum(c.isdigit() for c in file_name)
    if digit_count > 3:
        return 'No'
    
    return 'Yes'
```