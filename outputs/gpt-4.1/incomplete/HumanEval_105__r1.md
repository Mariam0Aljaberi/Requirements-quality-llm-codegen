```python
def by_length(arr):
    # ASSUMPTION: The input list arr contains only integers in the range 1 to 9 inclusive.
    # ASSUMPTION: If an integer outside 1-9 is encountered, it will raise a KeyError.
    # ASSUMPTION: The function name 'by_length' is used as specified, though it does not relate to the functionality.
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
    sorted_arr = sorted(arr, reverse=True)
    return [num_to_name[num] for num in sorted_arr]
```