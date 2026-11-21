```python
def move_one_ball(arr):
    # ASSUMPTION: "sorted in non-decreasing order" means strictly increasing or equal elements,
    # but since elements are distinct, it means strictly increasing order.
    # ASSUMPTION: The operation can be applied zero or more times, so the original array might already be sorted.
    # If arr is empty, return True as per requirement.
    if not arr:
        return True

    n = len(arr)

    # Since elements are distinct, the array is sorted if arr[i] < arr[i+1] for all i.
    # The operation is equivalent to rotating the array.
    # We need to check if there exists a rotation of arr that is sorted in strictly increasing order.

    # Find the number of "drops" where arr[i] > arr[i+1]
    drops = 0
    drop_index = -1
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            drops += 1
            drop_index = i
            if drops > 1:
                return False

    # If no drops, array is already sorted
    if drops == 0:
        return True

    # If exactly one drop, check if rotating the array so that arr[drop_index+1] is first element results in sorted array
    # The rotation point is drop_index + 1
    rotation_point = drop_index + 1
    rotated = arr[rotation_point:] + arr[:rotation_point]

    # Check if rotated is sorted strictly increasing
    for i in range(n - 1):
        if rotated[i] >= rotated[i + 1]:
            return False

    return True
```