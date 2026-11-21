```python
def add_elements(arr, k):
    # ASSUMPTION: arr is a non-empty list of integers.
    # ASSUMPTION: k is an integer such that 1 <= k <= len(arr).
    # Considering only the first k elements of arr.
    # Sum elements strictly less than 10; if none, return 0.
    total = sum(x for x in arr[:k] if x < 10)
    return total if total > 0 else 0
```