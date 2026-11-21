```python
def sorted_list_sum(lst):
    # ASSUMPTION: The function name "sorted_list_sum" is as given, though "sum" is misleading since no summation is done.
    # ASSUMPTION: Strings with even length are kept, including duplicates.
    # ASSUMPTION: Sorting is case-sensitive with uppercase letters before lowercase letters, which is the default behavior of sorted().
    filtered = [s for s in lst if len(s) % 2 == 0]
    return sorted(filtered)
```