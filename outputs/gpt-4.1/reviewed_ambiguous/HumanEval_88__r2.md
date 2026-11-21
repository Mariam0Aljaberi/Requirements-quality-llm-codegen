```python
def sort_array(array):
    # ASSUMPTION: The input list contains only non-negative integers as per the requirement.
    # ASSUMPTION: The function should not modify the input list, so we always return a new list.
    # ASSUMPTION: For a one-element list, return a new list with the same single element.
    # ASSUMPTION: For an empty list, return an empty list.
    if not array:
        return []
    if len(array) == 1:
        return [array[0]]
    edge_sum = array[0] + array[-1]
    if edge_sum % 2 == 1:
        return sorted(array)
    else:
        return sorted(array, reverse=True)
```