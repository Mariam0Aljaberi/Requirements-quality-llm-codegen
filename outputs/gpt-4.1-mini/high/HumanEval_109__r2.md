```python
def move_one_ball(arr):
    # ASSUMPTION: "sorted in non-decreasing order" means strictly increasing since elements are distinct.
    # ASSUMPTION: right shift zero times means the original array can be sorted.
    # If arr is empty, return True as per requirement.
    if not arr:
        return True

    n = len(arr)

    # Find the index where the order breaks (i.e., arr[i] > arr[i+1])
    # Since elements are distinct, strictly increasing means arr[i] < arr[i+1]
    breaks = 0
    break_index = -1
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            breaks += 1
            break_index = i
            if breaks > 1:
                return False

    # If no breaks, array is already sorted
    if breaks == 0:
        return True

    # Check if the last element is less than or equal to the first element after the break
    # Because after rotation, the array should be sorted
    # The rotation point is break_index + 1
    # After rotation, arr[break_index+1:] + arr[:break_index+1] should be sorted
    # Since elements are distinct, check arr[-1] <= arr[0] is not enough, must check arr[-1] < arr[0]
    if arr[-1] > arr[0]:
        return False

    return True
```