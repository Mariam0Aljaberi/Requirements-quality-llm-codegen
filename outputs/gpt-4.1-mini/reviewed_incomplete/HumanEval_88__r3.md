```python
def sort_array(array):
    # ASSUMPTION: The input list contains only non-negative integers as stated.
    # ASSUMPTION: The function returns a new list in all cases, never modifying the input list.
    if not array:
        return []
    if len(array) == 1:
        return [array[0]]
    first_last_sum = array[0] + array[-1]
    if first_last_sum % 2 == 1:
        return sorted(array)
    else:
        return array[:]
```