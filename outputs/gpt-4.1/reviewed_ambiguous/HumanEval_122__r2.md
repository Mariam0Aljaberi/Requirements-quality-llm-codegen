```python
def add_elements(arr, k):
    # ASSUMPTION: arr is a non-empty list of integers as per the requirement.
    # ASSUMPTION: 1 <= k <= len(arr) as per the requirement.
    # ASSUMPTION: Only the first k elements (arr[0] to arr[k-1]) are considered.
    # ASSUMPTION: "Strictly less than 10" means elements < 10.
    # ASSUMPTION: If none of the first k elements are < 10, return 0.
    return sum(x for x in arr[:k] if x < 10)
```