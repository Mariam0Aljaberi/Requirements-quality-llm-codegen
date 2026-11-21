```python
def sorted_list_sum(lst):
    # ASSUMPTION: "Remove every string that has an odd number of characters" means to filter out strings whose length is odd.
    # ASSUMPTION: "Keeping duplicates" means that if a string appears multiple times and has even length, all occurrences are kept.
    # ASSUMPTION: "Sorted order" means to sort the filtered list in ascending lexicographical order.
    filtered = [s for s in lst if len(s) % 2 == 0]
    return sorted(filtered)
```