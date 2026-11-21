```python
def reverse_delete(s, c):
    # ASSUMPTION: Characters in c are removed from s regardless of case (case-sensitive removal).
    # ASSUMPTION: An empty string after removal counts as a palindrome.
    filtered = [ch for ch in s if ch not in c]
    filtered_str = ''.join(filtered)
    return filtered_str == filtered_str[::-1]
```