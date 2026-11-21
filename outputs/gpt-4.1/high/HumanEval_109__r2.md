```python
def move_one_ball(arr):
    # ASSUMPTION: An empty array is considered sorted, so return True.
    # ASSUMPTION: The array contains distinct integers, so no duplicates.
    # ASSUMPTION: "Sorted in non-decreasing order" means strictly increasing due to distinctness.
    n = len(arr)
    if n == 0:
        return True

    # Find the number of places where arr[i] > arr[(i+1)%n]
    # This counts the number of "drops" in the circular array.
    drops = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            drops += 1

    # If there are 0 drops, it's already sorted.
    # If there is exactly 1 drop, a right shift can make it sorted.
    # Otherwise, it's not possible.
    return drops <= 1
```