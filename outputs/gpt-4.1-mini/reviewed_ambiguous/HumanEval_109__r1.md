```python
def move_one_ball(arr):
    # ASSUMPTION: "non-decreasing" means arr[i] <= arr[i+1] for all i.
    # ASSUMPTION: "some rotation" includes the rotation that moves nothing (i.e., the original list).
    # ASSUMPTION: The list contains distinct integers, so strictly increasing or non-decreasing is equivalent here.
    # If the list is empty, return True as per requirement.
    if not arr:
        return True

    n = len(arr)

    # Check if the array is already sorted non-decreasing
    def is_sorted(a):
        return all(a[i] <= a[i+1] for i in range(len(a)-1))

    if is_sorted(arr):
        return True

    # Since the list has distinct integers, a rotation that makes it sorted non-decreasing
    # means the list is a rotated sorted array.
    # We can check how many "drops" (where arr[i] > arr[i+1]) are in the array.
    # If there is more than one drop, no rotation can fix it.
    drops = 0
    drop_index = -1
    for i in range(n):
        if arr[i] > arr[(i+1) % n]:
            drops += 1
            drop_index = i
            if drops > 1:
                return False

    # If there is no drop, already sorted (handled above).
    # If there is exactly one drop, rotation starting at drop_index+1 will sort the array.
    return True
```