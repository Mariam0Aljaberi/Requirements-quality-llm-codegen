```python
def by_length(arr):
    # ASSUMPTION: "Strange number" means any integer not in the range 1 to 9 inclusive.
    # ASSUMPTION: Only integers between 1 and 9 inclusive are considered; others are ignored.
    # ASSUMPTION: If the input array is empty, return an empty array.
    # ASSUMPTION: The mapping is 1->"One", 2->"Two", ..., 9->"Nine".
    # ASSUMPTION: The function returns a list of strings corresponding to the names.

    digit_names = {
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

    # Filter only integers between 1 and 9 inclusive
    filtered = [x for x in arr if isinstance(x, int) and 1 <= x <= 9]

    # Sort the filtered numbers
    sorted_filtered = sorted(filtered)

    # Reverse the sorted list
    reversed_sorted = list(reversed(sorted_filtered))

    # Map each digit to its corresponding name
    result = [digit_names[num] for num in reversed_sorted]

    return result
```