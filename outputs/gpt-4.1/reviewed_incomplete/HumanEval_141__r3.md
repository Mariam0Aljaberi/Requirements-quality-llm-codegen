```python
def file_name_check(file_name):
    # ASSUMPTION: "Exactly one dot" means the string contains one and only one '.' character.
    # ASSUMPTION: "First character is a letter" includes Unicode letters (e.g., accented letters).
    # ASSUMPTION: The extension comparison is case-sensitive and must be exactly 'txt', 'exe', or 'dll'.
    # ASSUMPTION: The part before the dot must not be empty.
    if file_name.count('.') != 1:
        return 'No'
    name, ext = file_name.split('.')
    if not name:
        return 'No'
    if not name[0].isalpha():
        return 'No'
    if ext not in {'txt', 'exe', 'dll'}:
        return 'No'
    return 'Yes'
```