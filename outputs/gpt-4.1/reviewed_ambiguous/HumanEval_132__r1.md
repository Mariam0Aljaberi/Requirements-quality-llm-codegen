```python
def is_nested(string):
    # ASSUMPTION: Only '[' and ']' are valid characters in the input string.
    # ASSUMPTION: Return False for empty strings, unbalanced strings, or strings with no complete pair.
    # ASSUMPTION: A nested pair means at least one pair is entirely inside another, e.g., '[[]]'.
    # ASSUMPTION: Strings like '[]' or '[][]' (adjacent pairs, no nesting) return False.
    stack = []
    nested_found = False
    for char in string:
        if char == '[':
            # If stack is not empty, this '[' is inside another pair, so nesting is possible.
            if stack:
                nested_found = True
            stack.append('[')
        elif char == ']':
            if not stack:
                # Unbalanced: more closing than opening.
                return False
            stack.pop()
        else:
            # ASSUMPTION: Ignore invalid characters (should not occur per requirement).
            return False
    # After processing, stack should be empty for balanced brackets.
    if stack:
        return False
    return nested_found
```