```python
def by_length(arr):
    # ASSUMPTION: Elements less than 1 or greater than 9 are ignored.
    # ASSUMPTION: The English names are capitalized as specified.
    # ASSUMPTION: The order is reversed after filtering.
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