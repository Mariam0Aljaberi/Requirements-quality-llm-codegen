```python
def move_one_ball(arr):
    # ASSUMPTION: "shifting its elements" means performing a rotation (circular shift) of the list any number of times.
    # ASSUMPTION: "non-decreasing order" means sorted ascending with possible equal elements, but since elements are distinct, strictly increasing.
    # ASSUMPTION: If arr is empty, return True as per requirement.
    
    if not arr:
        return True
    
    n = len(arr)
    # Since elements are distinct, non-decreasing means strictly increasing.
    # Check if arr is a rotation of a sorted array.
    # Idea: Find the number of "drops" (where arr[i] > arr[i+1]) in the circular array.
    # If there is more than one drop, it cannot be sorted by rotation.
    
    drops = 0
    for i in range(n):
        if arr[i] > arr[(i+1) % n]:
            drops += 1
            if drops > 1:
                return False
    return True
```