```python
def is_nested(string):
    # ASSUMPTION: The input string consists only of '[' and ']' characters.
    # ASSUMPTION: An empty string should return False.
    # ASSUMPTION: We need to find any non-empty contiguous substring that is balanced.
    # A balanced substring means:
    # - For every prefix, number of '[' >= number of ']'
    # - Total number of '[' == total number of ']'
    n = len(string)
    if n == 0:
        return False

    # We can check all substrings efficiently by using prefix sums of counts of '[' and ']'.
    # But since we need to check the prefix condition for every prefix of the substring,
    # we must verify prefix balance for each candidate substring.

    # To optimize, we can try all substrings starting at each position,
    # and keep track of the balance as we extend the substring.
    # If at any point balance < 0, break early.
    # If at the end balance == 0 and length > 0, return True.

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
            if balance == 0 and end > start:
                # found a balanced substring of length > 0
                return True
    return False
```