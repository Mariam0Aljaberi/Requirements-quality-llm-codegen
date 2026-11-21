```python
def file_name_check(file_name):
    # ASSUMPTION: The input file_name is a string.
    # ASSUMPTION: The file extension check is case-sensitive (i.e., 'TXT' is invalid).
    # ASSUMPTION: Only ASCII letters are considered valid for the first character.
    # ASSUMPTION: Digits can appear anywhere in the file name, including before and after the dot, but the total count must not exceed 3.

    # Check for exactly one dot
    if file_name.count('.') != 1:
        return 'No'

    name_part, ext_part = file_name.split('.', 1)

    # Check that the substring before the dot is not empty and starts with a letter
    if not name_part or not name_part[0].isalpha():
        return 'No'

    # Check that the extension is one of the allowed ones
    if ext_part not in ['txt', 'exe', 'dll']:
        return 'No'

    # Count total digits in the file name
    digit_count = sum(1 for c in file_name if c.isdigit())
    if digit_count > 3:
        return 'No'

    return 'Yes'
```