```python
def by_length(arr):
    # ASSUMPTION: Only integers 1 through 9 (inclusive) are valid; otherwise, raise ValueError.
    # ASSUMPTION: The mapping is as follows: 1->One, 2->Two, ..., 9->Nine.
    # ASSUMPTION: The function returns an empty list if arr is empty.
    # ASSUMPTION: Duplicates are preserved in the output.
    # ASSUMPTION: The output list contains the English names with the first letter capitalized.
    num_to_name = {
        1: "One",
        2: "Two",
        3: "Three",
        4: "Four",
        5: "Five",
        6: "Six",
        7: "Seven",
        8: "Eight",
        9: "Nine"
    }
    if not arr:
        return []
    for x in arr:
        if x not in num_to_name:
            raise ValueError("All elements must be integers between 1 and 9 inclusive.")
    sorted_arr = sorted(arr, reverse=True)
    return [num_to_name[x] for x in sorted_arr]
```