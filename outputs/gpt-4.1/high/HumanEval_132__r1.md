```python
def is_nested(string):
    # ASSUMPTION: The input string contains only '[' and ']' characters, as per the requirement.
    # ASSUMPTION: A "correctly balanced bracket sequence" means every '[' has a matching ']' and brackets are properly nested.
    # ASSUMPTION: "At least one pair of brackets is nested" means there must be a substring like "[[]]" or deeper, i.e., nesting depth >= 2.
    n = len(string)
    for i in range(n):
        if string[i] == '[':
            stack = 0
            max_depth = 0
            for j in range(i, n):
                if string[j] == '[':
                    stack += 1
                    if stack > max_depth:
                        max_depth = stack
                else:  # string[j] == ']'
                    stack -= 1
                if stack < 0:
                    break  # Invalid substring, more ']' than '['
                if stack == 0:
                    # Substring string[i:j+1] is balanced
                    if max_depth >= 2:
                        return True
    return False
```