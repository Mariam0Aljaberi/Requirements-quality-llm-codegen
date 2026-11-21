```python
def by_length(arr):
    # ASSUMPTION: Only integers 1 through 9 (inclusive) are valid; otherwise, raise ValueError.
    # ASSUMPTION: The mapping is: 1->One, 2->Two, ..., 9->Nine, with capital first letter.
    # ASSUMPTION: Duplicates are preserved in the output.
    # ASSUMPTION: If arr is empty, return an empty list.
    num_to_word = {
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
        if x not in num_to_word:
            raise ValueError("All elements must be integers between 1 and 9 inclusive.")
    sorted_arr = sorted(arr, reverse=True)
    return [num_to_word[x] for x in sorted_arr]
```