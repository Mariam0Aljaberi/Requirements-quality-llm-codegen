```python
def is_nested(string):
    # ASSUMPTION: An empty string does not contain any substring, so return False.
    # ASSUMPTION: A "correctly balanced bracket sequence" means a non-empty substring where brackets are properly matched and nested.
    # ASSUMPTION: The substring must be contiguous (i.e., a slice of the original string).
    n = len(string)
    for i in range(n):
        balance = 0
        for j in range(i, n):
            if string[j] == '[':
                balance += 1
            else:  # string[j] == ']'
                balance -= 1
            if balance < 0:
                break  # Invalid, can't recover in this substring
            if balance == 0:
                # Found a non-empty, balanced substring from i to j (inclusive)
                return True
    return False
```