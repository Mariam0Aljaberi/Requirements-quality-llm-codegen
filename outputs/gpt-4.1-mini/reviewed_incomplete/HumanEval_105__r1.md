```python
def by_length(arr):
    # ASSUMPTION: The input list contains only integers.
    # ASSUMPTION: The English names are only for numbers 1 through 9 inclusive.
    # ASSUMPTION: The output list contains the English names capitalized as specified.
    if not arr:
        return []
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
    for num in arr:
        if num < 1 or num > 9:
            raise ValueError("All elements must be between 1 and 9 inclusive.")
    sorted_arr = sorted(arr, reverse=True)
    return [num_to_name[num] for num in sorted_arr]
```