```python
def file_name_check(file_name):
    # ASSUMPTION: "valid extension" means the part after the dot is non-empty and consists only of alphanumeric characters (including accented letters).
    # ASSUMPTION: The extension is case-insensitive and can contain digits and letters (including accented letters), but no other characters.
    # ASSUMPTION: The file name does not start or end with a dot, as that would make the part before or after the dot empty.
    # ASSUMPTION: Only the standard library is used; no external modules.

    # Condition (2): Exactly one dot
    if file_name.count('.') != 1:
        return 'No'

    name, ext = file_name.split('.', 1)

    # Condition (3): part before the dot is not empty and its first character is an alphabetic letter (including accented)
    if not name:
        return 'No'
    if not name[0].isalpha():
        return 'No'

    # Condition (1): at most three digit characters in the whole file_name
    digit_count = sum(c.isdigit() for c in file_name)
    if digit_count > 3:
        return 'No'

    # Condition (4): extension is non-empty and all characters are alphanumeric (including accented letters)
    if not ext:
        return 'No'
    if not all(c.isalnum() for c in ext):
        return 'No'

    return 'Yes'
```