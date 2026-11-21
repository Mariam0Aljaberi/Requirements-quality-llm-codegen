```python
def sorted_list_sum(lst):
    # ASSUMPTION: "Remove every string whose number of characters is odd" means to filter out strings with odd lengths.
    # ASSUMPTION: "Keeping duplicates" means that if a string appears multiple times and has even length, all occurrences are kept.
    # ASSUMPTION: "Sorted in case-sensitive alphabetical order" means using Python's default string sorting, where uppercase letters come before lowercase.
    # ASSUMPTION: If the input list is empty or all strings are filtered out, return an empty list.
    even_length_strings = [s for s in lst if len(s) % 2 == 0]
    return sorted(even_length_strings)
```