```python
def by_length(arr):
    # ASSUMPTION: Elements less than 1 or greater than 9 are ignored, including negatives and zeros.
    # ASSUMPTION: The mapping is 1 -> "One", 2 -> "Two", ..., 9 -> "Nine", with capital first letter.
    # ASSUMPTION: Duplicates are preserved in the output, in reverse order of their appearance in arr.
    # ASSUMPTION: If no valid elements remain after filtering, return an empty list.
    num_to_word = {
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
    result = [num_to_word[x] for x in reversed_filtered]
    return result
```