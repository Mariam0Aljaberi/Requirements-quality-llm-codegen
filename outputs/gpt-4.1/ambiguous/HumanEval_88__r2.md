```python
def sort_array(array):
    # ASSUMPTION: "Edge values" refers to the first and last elements of the list.
    # ASSUMPTION: For a list with only one element, both edge values are the same (sum is double that element).
    # ASSUMPTION: The input list should not be modified; return a new list.
    # ASSUMPTION: For an empty list, return an empty list.
    if not array:
        return []
    edge_sum = array[0] + array[-1]
    if edge_sum % 2 == 1:
        return sorted(array)
    else:
        return sorted(array, reverse=True)
```