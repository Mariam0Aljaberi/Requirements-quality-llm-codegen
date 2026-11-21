```python
def sorted_list_sum(lst):
    # ASSUMPTION: Strings with zero length (empty strings) are considered to have an even number of characters and should be kept.
    # ASSUMPTION: Duplicates are preserved in the output as per the requirement.
    # ASSUMPTION: Sorting is stable and should be by length (ascending), then alphabetically for equal lengths.
    even_length_strings = [s for s in lst if len(s) % 2 == 0]
    return sorted(even_length_strings, key=lambda s: (len(s), s))
```