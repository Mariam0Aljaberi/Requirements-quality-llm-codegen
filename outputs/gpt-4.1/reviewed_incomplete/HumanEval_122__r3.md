```python
def add_elements(arr, k):
    # ASSUMPTION: "at most two digits" means numbers from -99 to 99 inclusive (i.e., numbers with absolute value <= 99).
    # ASSUMPTION: The input arr is a non-empty list of integers, and 1 <= k <= len(arr) as per the requirement.
    # ASSUMPTION: If none of the first k elements qualify, return 0.
    return sum(x for x in arr[:k] if -99 <= x <= 99)
```