```python
def by_length(arr):
    # ASSUMPTION: Elements less than 1 or greater than 9 are ignored, including negatives and zeros.
    # ASSUMPTION: Duplicates are preserved in the output.
    # ASSUMPTION: The mapping is as follows: 1->"One", 2->"Two", ..., 9->"Nine".
    # ASSUMPTION: If no valid elements remain after filtering, return an empty list.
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
    filtered = [x for x in arr if 1 <= x <= 9]
    sorted_desc = sorted(filtered, reverse=True)
    result = [num_to_name[x] for x in sorted_desc]
    return result
```