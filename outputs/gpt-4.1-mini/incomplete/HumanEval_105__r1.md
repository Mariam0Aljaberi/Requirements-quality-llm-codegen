```python
def by_length(arr):
    # ASSUMPTION: The input list contains only integers from 1 to 9 inclusive.
    # ASSUMPTION: If the input list contains integers outside 1-9, they will be ignored.
    # ASSUMPTION: The function returns an empty list if input is empty or no valid integers found.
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
    filtered.sort(reverse=True)
    return [num_to_name[x] for x in filtered]
```