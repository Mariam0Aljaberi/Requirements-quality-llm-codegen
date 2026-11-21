```python
def is_nested(string):
    # ASSUMPTION: The input string contains only '[' and ']' characters, as per the requirement.
    # ASSUMPTION: The function should return False for the empty string, as specified.
    # ASSUMPTION: "Some contiguous substring" means any non-empty substring (of length >= 2) can be considered.
    # ASSUMPTION: "Correctly balanced bracket sequence" means:
    #   - The substring has equal number of '[' and ']'
    #   - Every prefix of the substring has at least as many '[' as ']'
    #   - The substring is non-empty

    n = len(string)
    if n == 0:
        return False

    # For each possible starting index
    for i in range(n):
        balance = 0
        # For each possible ending index (inclusive)
        for j in range(i, n):
            if string[j] == '[':
                balance += 1
            else:  # string[j] == ']'
                balance -= 1
            # If at any point balance goes negative, prefix is invalid
            if balance < 0:
                break
            # If balance is zero and substring is non-empty, it's a valid balanced substring
            if balance == 0 and j - i + 1 > 0:
                return True
    return False
```