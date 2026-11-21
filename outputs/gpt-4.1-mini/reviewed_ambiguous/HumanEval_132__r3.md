```python
def is_nested(string):
    # ASSUMPTION: The string contains only '[' and ']' characters.
    # ASSUMPTION: An empty string or string with no complete pairs returns False.
    # ASSUMPTION: Unbalanced strings return False and do not raise exceptions.
    # ASSUMPTION: Nested means at least one pair is fully inside another pair, e.g. "[[]]".
    
    stack = []
    nested_found = False
    
    for char in string:
        if char == '[':
            stack.append(char)
            # If stack length > 1, it means we have an opening bracket inside another pair
            if len(stack) > 1:
                nested_found = True
        elif char == ']':
            if not stack:
                # Unbalanced closing bracket
                return False
            stack.pop()
        else:
            # According to assumption, string only contains '[' and ']'
            # So this branch should never be reached.
            pass
    
    # If stack is not empty, string is unbalanced
    if stack:
        return False
    
    return nested_found
```