```python
def file_name_check(file_name):
    # ASSUMPTION: The file name is a non-empty string.
    # ASSUMPTION: Case sensitivity applies only to the extension check (must match exactly 'txt', 'exe', or 'dll').
    # ASSUMPTION: The dot '.' is used only once and separates the name and extension.
    # ASSUMPTION: The substring before the dot can contain any characters, but must start with a latin letter.
    # ASSUMPTION: Digits count applies to the entire file_name string, including extension and dot.

    # Check for exactly one dot
    if file_name.count('.') != 1:
        return 'No'

    name, ext = file_name.split('.', 1)

    # Check that name is not empty and starts with a latin letter
    if not name or not name[0].isalpha():
        return 'No'

    # Check extension validity
    if ext not in ['txt', 'exe', 'dll']:
        return 'No'

    # Count digits in the entire file_name
    digit_count = sum(c.isdigit() for c in file_name)
    if digit_count > 3:
        return 'No'

    return 'Yes'
```