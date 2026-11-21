```python
def add_elements(arr, k):
    # ASSUMPTION: arr is a non-empty list of integers.
    # ASSUMPTION: k is an integer such that 1 <= k <= len(arr).
    # ASSUMPTION: Only the first k elements of arr are considered.
    # ASSUMPTION: Elements strictly less than 10 means elements < 10.
    # ASSUMPTION: If no elements < 10 are found in the first k elements, return 0.
    
    return sum(x for x in arr[:k] if x < 10)
```