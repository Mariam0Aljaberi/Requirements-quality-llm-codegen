```python
def add_elements(arr, k):
    # ASSUMPTION: The input arr is a non-empty list of integers as per the requirement.
    # ASSUMPTION: k is an integer with 1 <= k <= len(arr), as per the requirement.
    # ASSUMPTION: "At most two digits" means the absolute value of the number is at most 99 (i.e., -99 <= x <= 99).
    # ASSUMPTION: The minus sign is not counted as a digit, so negative numbers in the range -99 to -1 are included.
    # ASSUMPTION: If no element qualifies, return 0.
    return sum(x for x in arr[:k] if -99 <= x <= 99)
```