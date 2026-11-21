```python
def move_one_ball(arr):
    # ASSUMPTION: The array is 0-indexed as per Python convention.
    # ASSUMPTION: An empty array is considered sorted, so return True.
    # ASSUMPTION: All elements are unique as per the requirement.
    n = len(arr)
    if n == 0:
        return True

    # Count the number of "drops" where arr[i] > arr[(i+1)%n]
    drops = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            drops += 1

    # If there are 0 drops, array is already sorted.
    # If there is exactly 1 drop, a right shift can sort the array.
    # More than 1 drop means not possible.
    return drops <= 1
```