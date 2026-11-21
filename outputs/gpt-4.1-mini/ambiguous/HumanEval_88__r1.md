```python
def sort_array(array):
    # ASSUMPTION: "edge values" means the first and last elements of the list.
    # ASSUMPTION: If the list has only one element, the sum of edge values is that element * 2.
    # ASSUMPTION: The input list contains only non-negative integers as stated.
    # ASSUMPTION: The input list should not be modified, so we work on a copy.
    if not array:
        return []
    edge_sum = array[0] + array[-1] if len(array) > 1 else array[0] * 2
    if edge_sum % 2 == 1:
        return sorted(array)
    else:
        return sorted(array, reverse=True)
```