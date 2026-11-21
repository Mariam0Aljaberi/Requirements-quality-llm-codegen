```python
def sorted_list_sum(lst):
    # ASSUMPTION: "Remove every string that has an odd number of characters" means to filter out strings whose length is odd.
    # ASSUMPTION: "Keeping duplicates" means that if a string appears multiple times and has even length, all occurrences are kept.
    # ASSUMPTION: "Sorted order" means lexicographical (alphabetical) order as per Python's default string sorting.
    # ASSUMPTION: The input list may be empty, in which case an empty list should be returned.
    even_length_strings = [s for s in lst if len(s) % 2 == 0]
    return sorted(even_length_strings)
```