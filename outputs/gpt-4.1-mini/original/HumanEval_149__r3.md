```python
def sorted_list_sum(lst):
    # ASSUMPTION: Since all words have the same length, filtering out odd lengths means either all or none are removed.
    # ASSUMPTION: The sorting by length is trivial because all lengths are equal, so sorting alphabetically is the effective sorting.
    # Filter out strings with odd length
    filtered = [s for s in lst if len(s) % 2 == 0]
    # Sort by length (all equal) and then alphabetically
    return sorted(filtered, key=lambda x: (len(x), x))
```