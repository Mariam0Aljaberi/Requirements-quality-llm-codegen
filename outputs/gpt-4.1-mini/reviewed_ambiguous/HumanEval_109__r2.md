```python
def move_one_ball(arr):
    # ASSUMPTION: "non-decreasing" means arr[i] <= arr[i+1] for all valid i.
    # ASSUMPTION: "some rotation" includes the rotation that moves nothing (i.e., the original list).
    # ASSUMPTION: The input list contains distinct integers, so strictly increasing or non-decreasing are equivalent here.
    if not arr:
        return True

    n = len(arr)

    # Check if the array is already sorted non-decreasing
    def is_sorted(a):
        return all(a[i] <= a[i+1] for i in range(len(a)-1))

    if is_sorted(arr):
        return True

    # Since elements are distinct, the array can be rotated to sorted if and only if
    # there is at most one place where arr[i] > arr[i+1].
    # Find the number of "drops" (places where arr[i] > arr[i+1])
    drops = 0
    drop_index = -1
    for i in range(n-1):
        if arr[i] > arr[i+1]:
            drops += 1
            drop_index = i
            if drops > 1:
                return False

    # If no drops, already sorted (handled above)
    # If exactly one drop, check if rotating at drop_index+1 makes it sorted
    # Rotation moves prefix arr[:k] to the end, so rotation at k = drop_index+1
    k = drop_index + 1
    rotated = arr[k:] + arr[:k]
    return is_sorted(rotated)
```