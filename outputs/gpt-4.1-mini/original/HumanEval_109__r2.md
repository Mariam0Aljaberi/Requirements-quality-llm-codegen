```python
def move_one_ball(arr):
    # ASSUMPTION: The array elements are unique as stated.
    # ASSUMPTION: An empty array is considered sorted, so return True.
    if not arr:
        return True

    n = len(arr)
    # Find the index where the order breaks (i.e., arr[i] > arr[i+1])
    # Since elements are unique, strictly increasing or equal is not possible,
    # so we look for strictly increasing order.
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

    # Check if the array can be rotated to sorted by right shifts.
    # The rotation point is break_index + 1
    # After rotation, the array should be sorted.
    # To simulate right shifts, rotating right by k is equivalent to rotating left by n-k.
    # Here, rotation point is break_index + 1, so left rotation by break_index + 1.
    # Let's check if arr[break_index+1:] + arr[:break_index+1] is sorted.

    rotated = arr[break_index + 1:] + arr[:break_index + 1]
    for i in range(n - 1):
        if rotated[i] > rotated[i + 1]:
            return False
    return True
```