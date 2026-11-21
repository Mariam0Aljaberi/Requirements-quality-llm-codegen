```python
def move_one_ball(arr):
    # ASSUMPTION: The input list arr contains only distinct integers as per the requirement.
    # ASSUMPTION: An empty list is considered as non-decreasing (returns True).
    # ASSUMPTION: "Non-decreasing" means strictly increasing here, since all elements are distinct.
    n = len(arr)
    if n == 0:
        return True

    # Count the number of "drops" (places where arr[i] > arr[i+1])
    drops = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            drops += 1
            if drops > 1:
                return False
    return True
```