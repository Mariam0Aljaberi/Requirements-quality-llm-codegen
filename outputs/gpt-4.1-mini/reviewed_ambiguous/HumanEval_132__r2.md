```python
def is_nested(string):
    # ASSUMPTION: The string contains only '[' and ']' characters as stated.
    # ASSUMPTION: An empty string or string with no complete pairs returns False.
    # ASSUMPTION: Unbalanced strings return False and do not raise exceptions.
    # ASSUMPTION: Nested means at least one pair is fully inside another pair, e.g. "[[]]".
    # ASSUMPTION: Adjacent pairs like "[][]" do not count as nested.

    stack = []
    nested_found = False

    for char in string:
        if char == '[':
            # Push the index or just a marker to stack
            stack.append(char)
            # If stack length > 1, it means we are inside another pair -> nested
            if len(stack) > 1:
                nested_found = True
        elif char == ']':
            if not stack:
                # Unbalanced closing bracket
                return False
            stack.pop()
        else:
            # According to requirement, string only contains '[' and ']'
            # So this branch should never be reached.
            pass

    # If stack is not empty, unbalanced opening brackets remain
    if stack:
        return False

    return nested_found
```