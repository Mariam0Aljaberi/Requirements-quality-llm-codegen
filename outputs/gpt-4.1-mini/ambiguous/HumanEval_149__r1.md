```python
def sorted_list_sum(lst):
    # ASSUMPTION: The function name "sorted_list_sum" is as given, though "sum" is not relevant to the requirement.
    # ASSUMPTION: Strings with even length are kept, including duplicates.
    # ASSUMPTION: Sorting is lexicographical (default string sort).
    filtered = [s for s in lst if len(s) % 2 == 0]
    return sorted(filtered)
```