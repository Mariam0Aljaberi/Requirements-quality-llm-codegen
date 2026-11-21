```python
def add_elements(arr, k):
    # ASSUMPTION: The parameter k is not used in the computation as per the requirement.
    # ASSUMPTION: Only elements in the range -99 to 99 inclusive are considered (at most two digits, minus sign not counted).
    # ASSUMPTION: If no element qualifies, return 0.
    return sum(x for x in arr if -99 <= x <= 99)
```