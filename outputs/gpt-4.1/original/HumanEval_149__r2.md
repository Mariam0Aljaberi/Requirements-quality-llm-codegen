```python
def sorted_list_sum(lst):
    # ASSUMPTION: The input list may contain empty strings, which have even length (0), so they should be kept.
    # ASSUMPTION: The input list may contain duplicate strings, and duplicates should be preserved in the output.
    # ASSUMPTION: The input list may be empty, in which case an empty list should be returned.
    # ASSUMPTION: All elements in the list are strings, as per the requirement.
    # ASSUMPTION: The requirement says "all words will have the same length", but since we are to sort by length and alphabetically, 
    #             we will still implement the sorting as described, in case the input violates this.
    filtered = [s for s in lst if len(s) % 2 == 0]
    return sorted(filtered, key=lambda x: (len(x), x))
```