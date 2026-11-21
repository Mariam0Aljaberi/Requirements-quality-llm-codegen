```python
def by_length(arr):
    # ASSUMPTION: Elements less than 1 or greater than 9 are ignored.
    # ASSUMPTION: The sorting is strictly descending by integer value before conversion.
    # ASSUMPTION: The English names correspond exactly to numbers 1 through 9 as given.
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
    filtered.sort(reverse=True)
    return [num_to_name[x] for x in filtered]
```