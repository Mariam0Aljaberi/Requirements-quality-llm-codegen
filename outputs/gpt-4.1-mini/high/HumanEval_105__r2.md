```python
def by_length(arr):
    # ASSUMPTION: The function name 'by_length' is as given, though the requirement does not mention length-based sorting.
    # ASSUMPTION: Only integers between 1 and 9 inclusive are considered.
    # ASSUMPTION: The output list contains the English names of the numbers with the first letter capitalized.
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