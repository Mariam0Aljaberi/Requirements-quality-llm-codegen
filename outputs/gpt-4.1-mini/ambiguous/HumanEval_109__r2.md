```python
def move_one_ball(arr):
    # ASSUMPTION: "shifting its elements" means rotating the list any number of times.
    # ASSUMPTION: "non-decreasing order" means sorted ascending (since elements are distinct, strictly increasing).
    # ASSUMPTION: empty list returns True as per requirement.
    if not arr:
        return True

    n = len(arr)
    # Find the index where the order breaks (where arr[i] > arr[i+1])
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

    # Check if rotating the array after break_index+1 results in sorted array
    rotated = arr[break_index + 1:] + arr[:break_index + 1]
    return all(rotated[i] < rotated[i + 1] for i in range(n - 1))
```