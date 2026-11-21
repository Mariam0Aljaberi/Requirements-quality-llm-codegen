```python
def sort_array(array):
    # ASSUMPTION: If the array is empty, return an empty list (since there are no elements to sort).
    # ASSUMPTION: The input array contains only non-negative integers as per the requirement.
    # ASSUMPTION: The function should not modify the original array, so we work on a copy.
    if not array:
        return []
    first = array[0]
    last = array[-1]
    total = first + last
    arr_copy = array[:]
    if total % 2 == 1:
        # Odd sum: sort ascending
        return sorted(arr_copy)
    else:
        # Even sum: sort descending
        return sorted(arr_copy, reverse=True)
```