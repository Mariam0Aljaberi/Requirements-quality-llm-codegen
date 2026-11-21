```python
def is_nested(string):
    # ASSUMPTION: The input string contains only '[' and ']' characters as stated.
    # ASSUMPTION: Nested means at least one pair of brackets is inside another pair, e.g. "[[]]" or "[[][]]".
    # ASSUMPTION: Adjacent brackets like "[][]" are not nested, only truly nested pairs count.
    
    depth = 0
    for char in string:
        if char == '[':
            depth += 1
            if depth > 1:
                return True
        elif char == ']':
            depth -= 1
    return False
```