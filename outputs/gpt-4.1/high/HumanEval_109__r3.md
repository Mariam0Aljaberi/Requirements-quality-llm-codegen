```python
def move_one_ball(arr):
    # ASSUMPTION: An empty array is considered sorted, so return True.
    # ASSUMPTION: The input list contains distinct integers as per the requirement.
    n = len(arr)
    if n == 0:
        return True

    # Count the number of "break points" where arr[i] > arr[(i+1)%n]
    # In a sorted (possibly rotated) array, there should be at most one such break.
    breaks = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            breaks += 1
            if breaks > 1:
                return False
    return True
```