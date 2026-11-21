```python
def file_name_check(file_name):
    # ASSUMPTION: "at most three digit characters" means anywhere in the file_name, not just before or after the dot.
    # ASSUMPTION: "letter" includes any Unicode character with the Unicode category 'L*', including accented letters.
    # ASSUMPTION: The dot must not be the first or last character (since both parts must be non-empty).
    # ASSUMPTION: Only one dot is allowed.
    # ASSUMPTION: The extension (after the dot) must be only lowercase English letters a-z, at least one character.
    import unicodedata

    # Check for exactly one dot
    if file_name.count('.') != 1:
        return 'No'

    # Split into name and extension
    name, ext = file_name.split('.', 1)

    # Both parts must be non-empty
    if not name or not ext:
        return 'No'

    # First character of name must be a letter (including accented)
    first_char = name[0]
    if not unicodedata.category(first_char).startswith('L'):
        return 'No'

    # Count digit characters in the whole file_name
    digit_count = sum(1 for c in file_name if c.isdigit())
    if digit_count > 3:
        return 'No'

    # Extension must be only lowercase English letters a-z
    if not all('a' <= c <= 'z' for c in ext):
        return 'No'

    return 'Yes'
```