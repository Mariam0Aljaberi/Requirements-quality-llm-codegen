```python
def move_one_ball(arr):
    # ASSUMPTION: "sorted in non-decreasing order" means strictly increasing since elements are distinct.
    # ASSUMPTION: right shift zero times means the original array can be sorted.
    # If arr is empty, return True as per requirement.
    if not arr:
        return True

    n = len(arr)

    # Since elements are distinct, the array is sorted if each element < next element.
    # We want to check if arr can be rotated (right shifted) some number of times to become sorted.
    # A right shift moves last element to front, equivalent to rotating the array.

    # The problem reduces to checking if arr is a rotated sorted array.
    # For a rotated sorted array with distinct elements, there is at most one place where arr[i] > arr[i+1].
    # If there is more than one such place, return False.
    # If there is zero or one such place, return True.

    count_breaks = 0
    for i in range(n):
        if arr[i] > arr[(i + 1) % n]:
            count_breaks += 1
            if count_breaks > 1:
                return False
    return True
```