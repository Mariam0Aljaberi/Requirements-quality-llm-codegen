```python
def sort_array(array):
    # ASSUMPTION: The input list contains only non-negative integers as per the requirement.
    # ASSUMPTION: If the input list is empty, return an empty list.
    # ASSUMPTION: The input list should not be modified, so we work on a copy or return a new list.
    # ASSUMPTION: For a single-element list, the sum is twice that element.
    if not array:
        return []
    total = array[0] + array[-1]
    if total % 2 == 1:
        return sorted(array)
    else:
        return list(array)
```