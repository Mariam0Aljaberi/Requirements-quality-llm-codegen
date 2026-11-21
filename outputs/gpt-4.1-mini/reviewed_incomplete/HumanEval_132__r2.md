```python
def is_nested(string):
    # ASSUMPTION: The input string consists only of '[' and ']'.
    # ASSUMPTION: An empty string returns False.
    # ASSUMPTION: We need to find any non-empty contiguous substring that is balanced.
    # A balanced substring means:
    # - For every prefix, number of '[' >= number of ']'
    # - Total number of '[' == number of ']'
    n = len(string)
    for start in range(n):
        balance = 0
        for end in range(start, n):
            if string[end] == '[':
                balance += 1
            else:
                balance -= 1
            if balance < 0:
                # prefix condition violated, no need to continue this substring
                break
            if balance == 0:
                # found a balanced substring
                return True
    return False
```