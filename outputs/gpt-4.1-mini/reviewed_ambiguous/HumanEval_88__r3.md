```python
def sort_array(array):
    # ASSUMPTION: The input list contains only non-negative integers as stated.
    # ASSUMPTION: If the list has one element, return a new list with that element.
    # ASSUMPTION: If the list is empty, return an empty list.
    # ASSUMPTION: The sum of the first and last elements determines sorting order.
    # ASSUMPTION: Sorting is done on all elements, not excluding edges.
    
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