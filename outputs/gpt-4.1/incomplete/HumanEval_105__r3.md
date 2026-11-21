```python
def by_length(arr):
    # ASSUMPTION: The input list arr contains only integers in the range 1 to 9 inclusive.
    # ASSUMPTION: If arr contains integers outside 1-9, they will be ignored.
    # ASSUMPTION: The function returns the English names with the first letter capitalized as specified.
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
    filtered = [x for x in arr if x in num_to_name]
    sorted_arr = sorted(filtered, reverse=True)
    return [num_to_name[x] for x in sorted_arr]
```