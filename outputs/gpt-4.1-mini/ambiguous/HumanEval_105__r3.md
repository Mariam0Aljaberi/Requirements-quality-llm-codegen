```python
def by_length(arr):
    # ASSUMPTION: Elements equal to 1 or 9 are included (inclusive range 1 to 9).
    # ASSUMPTION: The input list can contain any integers, including negatives and zeros.
    # ASSUMPTION: The output list should preserve duplicates and order after filtering and reversing.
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
    reversed_filtered = filtered[::-1]
    return [num_to_name[x] for x in reversed_filtered]
```