```python
def sort_array(array):
    # ASSUMPTION: If the array is empty, return an empty list.
    # ASSUMPTION: The array contains only non-negative integers as stated.
    if not array:
        return []
    total = array[0] + array[-1]
    if total % 2 == 1:
        return sorted(array)
    else:
        return sorted(array, reverse=True)
```