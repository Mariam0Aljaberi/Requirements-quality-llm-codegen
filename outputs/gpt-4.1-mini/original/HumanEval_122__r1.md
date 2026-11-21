```python
def add_elements(arr, k):
    # ASSUMPTION: "at most two digits" means the absolute value of the element is less than 100 (i.e., from -99 to 99 inclusive).
    # ASSUMPTION: Only the first k elements of arr are considered.
    # ASSUMPTION: k is guaranteed to be between 1 and len(arr), inclusive.
    total = 0
    for num in arr[:k]:
        if -99 <= num <= 99:
            total += num
    return total
```