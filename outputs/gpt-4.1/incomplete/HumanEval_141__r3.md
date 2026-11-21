```python
def file_name_check(file_name):
    # ASSUMPTION: The dot '.' must not be the first or last character (since part before/after must not be empty).
    # ASSUMPTION: Only the first character before the dot is checked for being an alphabetic letter (including accented letters).
    # ASSUMPTION: The extension check is case-sensitive and must be exactly 'txt', 'exe', or 'dll'.
    if file_name.count('.') != 1:
        return 'No'
    name, ext = file_name.split('.', 1)
    if not name:
        return 'No'
    if not name[0].isalpha():
        return 'No'
    if ext not in {'txt', 'exe', 'dll'}:
        return 'No'
    return 'Yes'
```