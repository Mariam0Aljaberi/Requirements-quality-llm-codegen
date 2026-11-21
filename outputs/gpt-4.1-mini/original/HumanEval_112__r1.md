```python
def reverse_delete(s, c):
    # ASSUMPTION: Characters in c are to be removed from s regardless of case sensitivity (case-sensitive removal).
    # ASSUMPTION: The palindrome check is case-sensitive.
    filtered = ''.join(ch for ch in s if ch not in c)
    return (filtered, filtered == filtered[::-1])
```