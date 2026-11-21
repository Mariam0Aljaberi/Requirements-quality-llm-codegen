```python
def file_name_check(file_name):
    # ASSUMPTION: "valid extension" means the extension part (after the dot) is non-empty and consists only of alphabetic letters (including accented letters).
    # ASSUMPTION: The check for alphabetic letters uses str.isalpha(), which supports accented letters.
    # ASSUMPTION: The file_name is a non-empty string.
    
    # Condition (2): exactly one dot '.'
    if file_name.count('.') != 1:
        return 'No'
    
    before_dot, after_dot = file_name.split('.', 1)
    
    # Condition (3): before the dot is not empty and its first character is an alphabetic letter (including accented)
    if not before_dot:
        return 'No'
    if not before_dot[0].isalpha():
        return 'No'
    
    # Condition (4): after the dot is a valid extension (non-empty and all alphabetic letters)
    if not after_dot:
        return 'No'
    if not all(ch.isalpha() for ch in after_dot):
        return 'No'
    
    # Condition (1): file_name contains at most three digit characters '0'-'9'
    digit_count = sum(ch.isdigit() for ch in file_name)
    if digit_count > 3:
        return 'No'
    
    return 'Yes'
```