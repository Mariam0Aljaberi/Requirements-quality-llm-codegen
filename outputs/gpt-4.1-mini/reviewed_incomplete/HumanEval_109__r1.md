```python
def move_one_ball(arr):
    # ASSUMPTION: "sorted in non-decreasing order" means strictly increasing since elements are distinct.
    # ASSUMPTION: The operation can be applied zero or more times, so the original array might already be sorted.
    # ASSUMPTION: If arr is empty, return True as per requirement.
    
    if not arr:
        return True
    
    n = len(arr)
    
    # Check if arr is already sorted
    if all(arr[i] < arr[i+1] for i in range(n-1)):
        return True
    
    # Since elements are distinct, the array can be sorted by rotation if and only if
    # there is at most one place where arr[i] > arr[i+1].
    # Find the number of such "drops"
    drops = 0
    drop_index = -1
    for i in range(n-1):
        if arr[i] > arr[i+1]:
            drops += 1
            drop_index = i
            if drops > 1:
                return False
    
    # If no drops, already sorted (handled above)
    # If exactly one drop, check if rotating arr so that arr[drop_index+1] becomes first element results in sorted array
    if drops == 1:
        # Rotate arr so that arr[drop_index+1] is first
        rotated = arr[drop_index+1:] + arr[:drop_index+1]
        # Check if rotated is sorted
        return all(rotated[i] < rotated[i+1] for i in range(n-1))
    
    # If drops == 0, already sorted (handled above)
    # If drops > 1, return False (handled above)
    return False
```