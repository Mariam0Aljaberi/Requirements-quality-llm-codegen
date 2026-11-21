```python
def file_name_check(file_name):
    # ASSUMPTION: "digit characters" means Unicode decimal digits, i.e., str.isdigit() returns True.
    # ASSUMPTION: "alphabetic letter" includes all Unicode letters, i.e., str.isalpha() returns True.
    # ASSUMPTION: The dot '.' must not be the first or last character (since part before/after must not be empty).
    # ASSUMPTION: Only the first dot is considered as the separator; if more than one dot, condition (2) fails.

    # Condition (2): Exactly one dot
    if file_name.count('.') != 1:
        return 'No'

    before_dot, after_dot = file_name.split('.', 1)

    # Condition (3): part before dot is not empty and first character is an alphabetic letter
    if not before_dot:
        return 'No'
    if not before_dot[0].isalpha():
        return 'No'

    # Condition (4): part after dot is exactly 'txt', 'exe', or 'dll' (case-sensitive)
    if after_dot not in {'txt', 'exe', 'dll'}:
        return 'No'

    # Condition (1): at most three digit characters in the whole file_name
    digit_count = sum(1 for c in file_name if c.isdigit())
    if digit_count > 3:
        return 'No'

    return 'Yes'
```