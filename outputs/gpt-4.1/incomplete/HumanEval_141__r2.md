```python
def file_name_check(file_name):
    # ASSUMPTION: Only the first and last part split by the single dot are considered (i.e., no leading/trailing whitespace is stripped).
    # ASSUMPTION: The check for alphabetic letter uses str.isalpha(), which supports accented letters in Unicode.
    # ASSUMPTION: The extension check is case-sensitive and must be exactly 'txt', 'exe', or 'dll'.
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