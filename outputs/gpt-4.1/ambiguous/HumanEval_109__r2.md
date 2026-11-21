```python
def move_one_ball(arr):
    # ASSUMPTION: "shifting its elements" means performing a rotation (moving elements from the front to the back or vice versa).
    # ASSUMPTION: The function should check if arr can be rotated (any number of times) to become sorted in non-decreasing order.
    # ASSUMPTION: Since all elements are distinct, "non-decreasing" is equivalent to "strictly increasing".
    # ASSUMPTION: An empty array is considered sorted, so return True.

    n = len(arr)
    if n == 0:
        return True

    # Count the number of places where arr[i] > arr[(i+1)%n]
    count_breaks = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            count_breaks += 1

    # If there is at most one such break, the array can be rotated to be sorted
    return count_breaks <= 1
```