```python
def file_name_check(file_name):
    # ASSUMPTION: "at most three digit characters" means anywhere in the whole file_name, not just before or after the dot.
    # ASSUMPTION: "letter" includes any Unicode character with the Unicode category starting with 'L' (i.e., isalpha() returns True).
    # ASSUMPTION: The dot must not be the first or last character (since both parts must be non-empty).
    # ASSUMPTION: Only one dot is allowed.
    # ASSUMPTION: The extension (after the dot) must be only lowercase ASCII letters a-z, at least one character.
    # ASSUMPTION: The function returns 'Yes' or 'No' as strings.

    import unicodedata

    # Check for exactly one dot and split
    if file_name.count('.') != 1:
        return 'No'
    name, ext = file_name.split('.', 1)

    # Both parts must be non-empty
    if not name or not ext:
        return 'No'

    # Check that the first character of name is a letter (including accented letters)
    first_char = name[0]
    if not first_char.isalpha():
        return 'No'

    # Check that ext contains only lowercase English letters a-z
    if not ext.isalpha() or not ext.islower() or not ext.isascii():
        return 'No'

    # Count digit characters in the whole file_name
    digit_count = sum(1 for c in file_name if c.isdigit())
    if digit_count > 3:
        return 'No'

    return 'Yes'
```