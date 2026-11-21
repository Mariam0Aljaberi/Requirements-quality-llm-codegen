```python
def move_one_ball(arr):
    # ASSUMPTION: The array elements are unique as stated.
    # ASSUMPTION: An empty array is considered sorted, so return True.
    # ASSUMPTION: Non-decreasing order means sorted ascending with no duplicates (unique elements).
    if not arr:
        return True

    n = len(arr)
    # Find the index where the order breaks (i.e., arr[i] > arr[i+1])
    # Since elements are unique, strictly increasing order is expected in sorted array.
    break_points = 0
    break_index = -1
    for i in range(n - 1):
        if arr[i] > arr[i + 1]:
            break_points += 1
            break_index = i
            if break_points > 1:
                return False

    # If no break point, array is already sorted
    if break_points == 0:
        return True

    # Check if rotating the array so that arr[break_index+1] becomes the first element results in sorted array
    # This corresponds to right shifting the array n - (break_index + 1) times
    rotated = arr[break_index + 1:] + arr[:break_index + 1]

    # Check if rotated array is sorted
    for i in range(n - 1):
        if rotated[i] > rotated[i + 1]:
            return False

    return True
```