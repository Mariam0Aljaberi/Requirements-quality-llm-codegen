```python
def is_nested(string):
    # ASSUMPTION: The input string contains only '[' and ']' characters as stated.
    # ASSUMPTION: A "correctly balanced bracket sequence" means every '[' has a matching ']' and brackets are properly nested.
    # ASSUMPTION: We need to find any contiguous substring that is balanced and contains at least one nested pair,
    #             i.e., at least one pair of brackets inside another pair (depth >= 2).
    n = len(string)
    
    # We'll check all substrings for balanced brackets with nesting.
    # To optimize, we can skip substrings shorter than 4 because "[[]]" is the smallest nested balanced substring.
    for start in range(n):
        stack = []
        max_depth = 0
        for end in range(start, n):
            char = string[end]
            if char == '[':
                stack.append('[')
                if len(stack) > max_depth:
                    max_depth = len(stack)
            else:  # char == ']'
                if not stack:
                    # Unbalanced closing bracket, break early
                    break
                stack.pop()
                if not stack:
                    # Balanced substring from start to end
                    # Check if max_depth >= 2 (nested)
                    if max_depth >= 2:
                        return True
        # If stack not empty here, substring is unbalanced, continue to next start
    return False
```