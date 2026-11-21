```python
def sorted_list_sum(lst):
    # ASSUMPTION: The input list may contain any strings, including empty strings.
    # ASSUMPTION: Strings with even length include empty strings (length 0).
    # ASSUMPTION: Sorting is case-sensitive with uppercase letters before lowercase letters,
    #             which is the default behavior of Python's sorted().
    filtered = [s for s in lst if len(s) % 2 == 0]
    return sorted(filtered)
```