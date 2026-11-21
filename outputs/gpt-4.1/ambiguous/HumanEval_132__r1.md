```python
def is_nested(string):
    # ASSUMPTION: An empty string or a string with no brackets is not considered nested, so return False.
    # ASSUMPTION: The string may be unbalanced; we only care if any bracket is inside another.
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