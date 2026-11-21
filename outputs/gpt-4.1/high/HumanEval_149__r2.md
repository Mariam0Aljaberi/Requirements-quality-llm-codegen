```python
def sorted_list_sum(lst):
    # ASSUMPTION: Strings with an even number of characters are kept, odd-length strings are removed.
    # ASSUMPTION: Duplicates are preserved in the output.
    # ASSUMPTION: Sorting is by length (ascending), then alphabetically for equal lengths.
    # ASSUMPTION: The input list may be empty; in that case, return an empty list.
    even_length_strings = [s for s in lst if len(s) % 2 == 0]
    return sorted(even_length_strings, key=lambda s: (len(s), s))
```