```python
def sort_array(array):
    # ASSUMPTION: The input list contains only non-negative integers as per the requirement.
    # ASSUMPTION: The function should not modify the input list, so we will work on a copy.
    # ASSUMPTION: For a list with one element, that element is both the first and last.
    # ASSUMPTION: For an empty list, return an empty list.
    if not array:
        return []
    first = array[0]
    last = array[-1]
    total = first + last
    if total % 2 == 1:
        # Odd sum: sort ascending
        return sorted(array)
    else:
        # Even sum: sort descending
        return sorted(array, reverse=True)
```