```python
def sort_array(array):
    # ASSUMPTION: The input list contains only non-negative integers as stated.
    # ASSUMPTION: For an empty list, return an empty list as specified.
    # ASSUMPTION: The input list should not be modified, so work on a copy.
    if not array:
        return []
    total = array[0] + array[-1]
    if total % 2 == 1:
        return sorted(array)
    else:
        return sorted(array, reverse=True)
```