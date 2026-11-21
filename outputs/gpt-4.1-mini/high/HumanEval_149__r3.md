```python
def sorted_list_sum(lst):
    # ASSUMPTION: The input list may contain duplicates and strings of varying lengths.
    # ASSUMPTION: Strings with odd length are removed entirely.
    # ASSUMPTION: The remaining strings are sorted by length ascending, then alphabetically.
    # ASSUMPTION: The function returns the filtered and sorted list, keeping duplicates.
    
    filtered = [s for s in lst if len(s) % 2 == 0]
    return sorted(filtered, key=lambda x: (len(x), x))
```