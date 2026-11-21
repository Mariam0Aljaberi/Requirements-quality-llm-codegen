```python
def add_elements(arr, k):
    # ASSUMPTION: "at most two digits" means the absolute value of the element is between 0 and 99 inclusive.
    # ASSUMPTION: The input list arr is non-empty and k is between 1 and len(arr), inclusive, as stated.
    total = 0
    for num in arr[:k]:
        if -99 <= num <= 99:
            total += num
    return total
```