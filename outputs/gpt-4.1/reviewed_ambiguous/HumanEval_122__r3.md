```python
def add_elements(arr, k):
    # ASSUMPTION: arr is a non-empty list of integers as per requirement.
    # ASSUMPTION: 1 <= k <= len(arr) as per requirement.
    # ASSUMPTION: Only the first k elements of arr are considered.
    # ASSUMPTION: "Strictly less than 10" means elements < 10.
    return sum(x for x in arr[:k] if x < 10)
```