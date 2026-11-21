```python
def add_elements(arr, k):
    # ASSUMPTION: arr is a non-empty list of integers.
    # ASSUMPTION: k is an integer such that 1 <= k <= len(arr).
    # Considering only the first k elements of arr.
    # Sum elements strictly less than 10; if none, return 0.
    total = 0
    for i in range(k):
        if arr[i] < 10:
            total += arr[i]
    return total
```