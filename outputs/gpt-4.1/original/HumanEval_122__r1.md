```python
def add_elements(arr, k):
    # ASSUMPTION: "at most two digits" means the absolute value of the element is less than 100 (i.e., -99 to 99 inclusive).
    # ASSUMPTION: Only the first k elements of arr are considered.
    # ASSUMPTION: arr is non-empty and k is valid as per constraints.
    return sum(x for x in arr[:k] if -99 <= x <= 99)
```