```python
def sort_array(array):
    # ASSUMPTION: The input list contains only non-negative integers as per the requirement.
    # ASSUMPTION: The input list should not be modified, so we will not sort in-place.
    # ASSUMPTION: For a one-element list, return a new list with that element.
    # ASSUMPTION: For an empty list, return an empty list.
    if not array:
        return []
    if len(array) == 1:
        return [array[0]]
    edge_sum = array[0] + array[-1]
    if edge_sum % 2 == 1:
        # Odd sum: sort ascending
        return sorted(array)
    else:
        # Even sum: sort descending
        return sorted(array, reverse=True)
```