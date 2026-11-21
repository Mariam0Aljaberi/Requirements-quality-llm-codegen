```python
def is_nested(string):
    # ASSUMPTION: The input string contains only '[' and ']' characters.
    # ASSUMPTION: "Nested" means at least one pair of brackets is fully inside another pair, e.g., "[[]]".
    # ASSUMPTION: The substring must be contiguous and itself a balanced bracket sequence with nesting.
    n = len(string)
    for i in range(n):
        if string[i] == '[':
            stack = []
            max_depth = 0
            for j in range(i, n):
                if string[j] == '[':
                    stack.append('[')
                    max_depth = max(max_depth, len(stack))
                else:  # string[j] == ']'
                    if not stack:
                        break  # Unbalanced, stop this substring
                    stack.pop()
                    if not stack:
                        # Substring string[i:j+1] is balanced
                        # Check if max_depth >= 2 (i.e., at least one nested pair)
                        if max_depth >= 2:
                            return True
                        break  # No need to check longer substrings starting at i
    return False
```