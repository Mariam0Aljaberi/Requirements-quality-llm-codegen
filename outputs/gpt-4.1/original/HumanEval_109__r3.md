```python
def move_one_ball(arr):
    # ASSUMPTION: The array is 0-indexed as per Python convention.
    # ASSUMPTION: If the array is empty, return True as per requirement.
    # ASSUMPTION: All elements are unique as per the note.
    # ASSUMPTION: "Non-decreasing order" means strictly increasing due to uniqueness.

    if not arr:
        return True

    n = len(arr)
    count_breaks = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            count_breaks += 1
            if count_breaks > 1:
                return False
    return True
```