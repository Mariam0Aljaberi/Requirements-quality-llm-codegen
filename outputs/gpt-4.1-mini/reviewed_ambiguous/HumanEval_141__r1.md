```python
def file_name_check(file_name):
    # ASSUMPTION: Accented letters count as letters, so we use str.isalpha() which supports Unicode letters.
    # ASSUMPTION: The dot must appear exactly once and separate the file name into two parts.
    # ASSUMPTION: The part before the dot must be non-empty and start with a letter (including accented letters).
    # ASSUMPTION: The part after the dot must be non-empty and contain only lowercase English letters a-z.
    # ASSUMPTION: The count of digit characters (0-9) is counted over the entire file_name string.

    if file_name.count('.') != 1:
        return 'No'

    before_dot, after_dot = file_name.split('.', 1)

    if not before_dot:
        return 'No'
    if not after_dot:
        return 'No'

    # Check first character of before_dot is a letter (including accented)
    if not before_dot[0].isalpha():
        return 'No'

    # Check after_dot contains only lowercase English letters a-z
    if not all('a' <= c <= 'z' for c in after_dot):
        return 'No'

    # Count digits in entire file_name
    digit_count = sum(c.isdigit() for c in file_name)
    if digit_count > 3:
        return 'No'

    return 'Yes'
```