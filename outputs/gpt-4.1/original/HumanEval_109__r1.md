```python
def move_one_ball(arr):
    # ASSUMPTION: The array is 0-indexed as per Python convention, despite the description using arr[1], arr[2], ..., arr[N].
    # ASSUMPTION: If the array is empty, return True as per the requirement.
    # ASSUMPTION: All elements are unique, so no duplicates to consider.
    # ASSUMPTION: "Non-decreasing order" means strictly increasing due to uniqueness.

    n = len(arr)
    if n == 0:
        return True

    # Count the number of places where the next element is less than the current
    count = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            count += 1

    # If there is at most one such place, the array can be rotated to sorted order
    return count <= 1
```