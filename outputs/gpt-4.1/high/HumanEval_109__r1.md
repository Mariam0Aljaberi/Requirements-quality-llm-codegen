```python
def move_one_ball(arr):
    # ASSUMPTION: An empty array is considered sorted, so return True.
    # ASSUMPTION: "Sorted in non-decreasing order" means strictly increasing since all elements are distinct.
    # ASSUMPTION: Only right shifts are allowed, any number of times (including zero).
    # ASSUMPTION: The function should check if any right-shifted version of arr is sorted in increasing order.

    n = len(arr)
    if n == 0:
        return True

    # Find the number of places where arr[i] > arr[(i+1)%n]
    # This is the number of "breaks" in the increasing order.
    breaks = 0
    for i in range(n):
        if arr[i] > arr[(i+1)%n]:
            breaks += 1

    # If there are 0 breaks, arr is already sorted.
    # If there is exactly 1 break, a rotation can make it sorted.
    # More than 1 break means it's impossible.
    return breaks <= 1
```