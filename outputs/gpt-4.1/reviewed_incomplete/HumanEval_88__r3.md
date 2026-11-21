```python
def sort_array(array):
    # ASSUMPTION: The input list contains only non-negative integers as per the requirement.
    # ASSUMPTION: The function should not modify the input list, so all returned lists are new copies.
    # ASSUMPTION: If the list is empty, return an empty list.
    # ASSUMPTION: If the list has one element, return a new list containing that element.
    # ASSUMPTION: "First and last" refers to array[0] and array[-1].
    # ASSUMPTION: "Sorted in ascending order" means using the default sort order for integers.
    # ASSUMPTION: "Original order" means a shallow copy of the input list.
    if not array:
        return []
    if len(array) == 1:
        return [array[0]]
    sum_first_last = array[0] + array[-1]
    if sum_first_last % 2 == 1:
        return sorted(array)
    else:
        return list(array)
```