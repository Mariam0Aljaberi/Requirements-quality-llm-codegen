```python
def is_nested(string):
    # ASSUMPTION: The input string consists only of '[' and ']'.
    # ASSUMPTION: The function returns False if the string is empty.
    # ASSUMPTION: We need to find any non-empty contiguous substring that is a balanced bracket sequence.
    # A balanced bracket sequence means:
    # - For every prefix, number of '[' >= number of ']'
    # - Total number of '[' == total number of ']'
    n = len(string)
    if n == 0:
        return False

    # We check all substrings of length at least 2 (since balanced must be non-empty and equal number of '[' and ']')
    for start in range(n):
        balance = 0
        for end in range(start, n):
            if string[end] == '[':
                balance += 1
            else:
                balance -= 1
            # If balance goes negative, prefix condition fails, break early
            if balance < 0:
                break
            # If balance is zero and substring length > 0, we found a balanced substring
            if balance == 0 and end > start:
                return True
    return False
```