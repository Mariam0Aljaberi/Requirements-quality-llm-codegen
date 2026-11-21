```python
def sort_array(array):
    # ASSUMPTION: The input list contains only non-negative integers as stated.
    # ASSUMPTION: The function returns a new list and does not modify the input list.
    # ASSUMPTION: If the list has one element, return a new list containing that element.
    # ASSUMPTION: Sum of first and last elements is calculated as array[0] + array[-1].
    # ASSUMPTION: Odd sum means sum % 2 == 1, even sum means sum % 2 == 0.
    if not array:
        return []
    if len(array) == 1:
        return [array[0]]
    total = array[0] + array[-1]
    if total % 2 == 1:
        return sorted(array)
    else:
        return array[:]
```