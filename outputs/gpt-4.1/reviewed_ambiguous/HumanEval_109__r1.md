```python
def move_one_ball(arr):
    # ASSUMPTION: The input list arr contains only distinct integers as per the requirement.
    # ASSUMPTION: An empty list is considered as non-decreasing by definition.
    # ASSUMPTION: "Non-decreasing" means each element is less than or equal to the next, but since all elements are distinct, it is strictly increasing.
    # ASSUMPTION: "Some rotation" means moving any prefix (possibly empty or the whole list) to the end, including no rotation.
    n = len(arr)
    if n == 0:
        return True

    # Count the number of "drops" where arr[i] > arr[i+1] (with wrap-around)
    drops = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            drops += 1
            if drops > 1:
                return False
    return True
```