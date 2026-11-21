```python
def add_elements(arr, k):
    # ASSUMPTION: k is always valid (1 <= k <= len(arr)) as per requirement.
    # ASSUMPTION: "at most two digits" means the absolute value of the element is between 0 and 99 inclusive.
    total = 0
    for num in arr[:k]:
        if -99 <= num <= 99:
            total += num
    return total
```