```python
def sort_array(array):
    # ASSUMPTION: If the list is empty, return an empty list as specified.
    # ASSUMPTION: For a single-element list, the first and last element are the same.
    # ASSUMPTION: The input list contains only non-negative integers as stated.
    # ASSUMPTION: The input list should not be modified, so create a copy before sorting.
    
    if not array:
        return []
    
    first_last_sum = array[0] + array[-1]
    if first_last_sum % 2 == 1:
        return sorted(array)
    else:
        return array[:]
```