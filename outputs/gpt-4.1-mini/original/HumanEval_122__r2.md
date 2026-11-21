```python
def add_elements(arr, k):
    # ASSUMPTION: "at most two digits" means the absolute value of the element is less than 100 (i.e., from -99 to 99 inclusive).
    # ASSUMPTION: Only consider the first k elements of arr.
    # ASSUMPTION: arr is non-empty and k is valid as per constraints.
    total = 0
    for num in arr[:k]:
        if abs(num) < 100:
            total += num
    return total
```