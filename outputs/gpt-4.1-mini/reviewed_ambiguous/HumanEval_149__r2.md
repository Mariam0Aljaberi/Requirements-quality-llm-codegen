```python
def sorted_list_sum(lst):
    # ASSUMPTION: The input list may contain any strings, including empty strings.
    # ASSUMPTION: Strings with even length include empty strings (length 0 is even).
    # ASSUMPTION: Sorting is done using the default Python string comparison, which is case-sensitive and places uppercase letters before lowercase.
    filtered = [s for s in lst if len(s) % 2 == 0]
    return sorted(filtered)
```