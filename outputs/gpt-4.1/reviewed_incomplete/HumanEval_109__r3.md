```python
def move_one_ball(arr):
    # ASSUMPTION: "sorted in non-decreasing order" means strictly increasing since all elements are distinct.
    # ASSUMPTION: If arr is empty, return True as per requirement.
    n = len(arr)
    if n == 0:
        return True

    # Find the number of places where arr[i] > arr[i+1] (with wrap-around)
    count = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            count += 1

    # If there are 0 or 1 such places, it's possible to rotate to sorted order
    return count <= 1
```