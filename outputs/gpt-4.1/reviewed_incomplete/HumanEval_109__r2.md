```python
def move_one_ball(arr):
    # ASSUMPTION: "sorted in non-decreasing order" means strictly increasing order since all elements are distinct.
    # ASSUMPTION: If arr is empty, return True as per requirement.
    if not arr:
        return True

    n = len(arr)
    count_breaks = 0
    break_index = -1

    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            count_breaks += 1
            break_index = i

    if count_breaks == 0:
        # Already sorted
        return True
    elif count_breaks == 1:
        # Check if rotating after the break gives sorted array
        rotated = arr[break_index + 1:] + arr[:break_index + 1]
        return all(rotated[i] < rotated[i + 1] for i in range(n - 1))
    else:
        return False
```