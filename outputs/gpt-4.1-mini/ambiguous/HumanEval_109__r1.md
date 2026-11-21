```python
def move_one_ball(arr):
    # ASSUMPTION: "shifting its elements" means rotating the list any number of times.
    # ASSUMPTION: "non-decreasing order" means sorted ascending with possible equal elements,
    # but since elements are distinct, strictly increasing order.
    # ASSUMPTION: empty list returns True as per requirement.
    if not arr:
        return True

    n = len(arr)
    # Since elements are distinct, we can check how many "drops" there are in the array.
    # A "drop" is where arr[i] > arr[i+1].
    # If there is more than one drop, no single rotation can sort the array.
    drops = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            drops += 1
            if drops > 1:
                return False
    return True
```