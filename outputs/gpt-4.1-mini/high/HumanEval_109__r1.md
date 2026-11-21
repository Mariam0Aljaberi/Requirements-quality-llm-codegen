```python
def move_one_ball(arr):
    # ASSUMPTION: "sorted in non-decreasing order" means strictly increasing since elements are distinct.
    # ASSUMPTION: right shift zero times means the original array can be sorted as is.
    if not arr:
        return True

    n = len(arr)
    # Find the index where the order breaks (i.e., arr[i] > arr[i+1])
    breaks = 0
    break_index = -1
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            breaks += 1
            break_index = i
            if breaks > 1:
                return False

    # If no breaks, array is already sorted
    if breaks == 0:
        return True

    # Check if rotating the array so that arr[break_index+1] becomes the first element results in a sorted array
    rotated = arr[break_index + 1:] + arr[:break_index + 1]
    return all(rotated[i] < rotated[i + 1] for i in range(n - 1))
```