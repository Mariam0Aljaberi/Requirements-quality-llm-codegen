```python
def sort_array(array):
    # ASSUMPTION: The input list contains only non-negative integers as per the requirement.
    # ASSUMPTION: The input list should not be modified, so we will not sort it in place.
    # ASSUMPTION: For a list with one element, that element is both the first and last element.
    # ASSUMPTION: For an empty list, return an empty list.
    if not array:
        return []
    total = array[0] + array[-1]
    if total % 2 == 1:
        return sorted(array)
    else:
        return list(array)
```