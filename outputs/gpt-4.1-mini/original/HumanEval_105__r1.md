```python
def by_length(arr):
    # ASSUMPTION: "strange number" means any integer not between 1 and 9 inclusive.
    # ASSUMPTION: The input array can contain any integers, including negatives and zeros.
    # ASSUMPTION: The output should be a list of strings corresponding to the digit names.
    # ASSUMPTION: If the input array is empty or no valid digits found, return an empty list.
    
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
    
    filtered = [x for x in arr if 1 <= x <= 9]
    filtered.sort()
    filtered.reverse()
    return [digit_names[x] for x in filtered]
```