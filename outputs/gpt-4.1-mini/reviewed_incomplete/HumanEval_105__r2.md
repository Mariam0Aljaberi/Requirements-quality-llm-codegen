```python
def by_length(arr):
    # ASSUMPTION: The function only accepts integers from 1 to 9 inclusive.
    # ASSUMPTION: If arr is empty, return an empty list immediately.
    # ASSUMPTION: The output list contains English names capitalized, corresponding to sorted descending numeric values.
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
    for num in arr:
        if not (1 <= num <= 9):
            raise ValueError("All elements must be integers between 1 and 9 inclusive.")
    sorted_arr = sorted(arr, reverse=True)
    return [num_to_name[num] for num in sorted_arr]
```