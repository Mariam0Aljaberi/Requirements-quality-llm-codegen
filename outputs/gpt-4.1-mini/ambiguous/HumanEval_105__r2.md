```python
def by_length(arr):
    # ASSUMPTION: Only integers between 1 and 9 inclusive are considered.
    # ASSUMPTION: The input list may contain duplicates and they should be preserved.
    # ASSUMPTION: The output list should have the filtered elements reversed in order.
    # ASSUMPTION: The English names are capitalized as specified.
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
    filtered.reverse()
    return [num_to_name[x] for x in filtered]
```