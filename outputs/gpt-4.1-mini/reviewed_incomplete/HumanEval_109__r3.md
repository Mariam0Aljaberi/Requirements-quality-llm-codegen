```python
def move_one_ball(arr):
    # ASSUMPTION: "sorted in non-decreasing order" means strictly increasing or equal elements,
    # but since elements are distinct, it means strictly increasing order.
    # ASSUMPTION: The operation can be applied zero or more times, so the original array might already be sorted.
    # ASSUMPTION: If arr is empty, return True as per requirement.
    
    if not arr:
        return True
    
    n = len(arr)
    
    # Since elements are distinct, the array is sorted if arr[i] < arr[i+1] for all i.
    # The operation is rotating the array by moving the first element to the end.
    # We want to check if any rotation of arr is sorted.
    
    # Find the index where the order breaks (if any)
    # Because the array is distinct, there can be at most one place where arr[i] > arr[i+1]
    # If more than one such place, no rotation can sort the array.
    
    count_breaks = 0
    break_index = -1
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            count_breaks += 1
            break_index = i
            if count_breaks > 1:
                return False
    
    # If no breaks, array is already sorted
    if count_breaks == 0:
        return True
    
    # If exactly one break, check if rotating arr by break_index+1 makes it sorted
    # Rotation by k means arr[k:] + arr[:k]
    k = break_index + 1
    rotated = arr[k:] + arr[:k]
    
    # Check if rotated is sorted strictly increasing
    for i in range(n - 1):
        if rotated[i] >= rotated[i + 1]:
            return False
    return True
```