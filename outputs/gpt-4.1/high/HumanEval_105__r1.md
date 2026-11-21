```python
def by_length(arr):
    # ASSUMPTION: Elements less than 1 or greater than 9 are ignored, including non-integers if present.
    # ASSUMPTION: The mapping is fixed for 1-9 as specified.
    # ASSUMPTION: Duplicates are preserved in the output.
    # ASSUMPTION: The function returns an empty list if no valid elements remain.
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
    filtered = [x for x in arr if isinstance(x, int) and 1 <= x <= 9]
    sorted_desc = sorted(filtered, reverse=True)
    return [num_to_name[x] for x in sorted_desc]
```