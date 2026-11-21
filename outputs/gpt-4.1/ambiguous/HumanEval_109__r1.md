```python
def move_one_ball(arr):
    # ASSUMPTION: "shifting its elements" means performing a rotation (moving a contiguous prefix to the end or vice versa).
    # ASSUMPTION: An empty array is considered sorted, so return True.
    # ASSUMPTION: The array contains distinct integers, so no duplicates.
    if not arr:
        return True

    n = len(arr)
    count = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            count += 1
            if count > 1:
                return False
    return True
```