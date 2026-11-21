```python
def triples_sum_to_zero(l: list):
    # ASSUMPTION: "three distinct elements" means three elements at different indices, not necessarily distinct values.
    # ASSUMPTION: The input list can contain duplicates.
    if len(l) < 3:
        return False
    l.sort()
    n = len(l)
    for i in range(n - 2):
        # To avoid checking the same element for i multiple times (optional optimization)
        if i > 0 and l[i] == l[i - 1]:
            continue
        left, right = i + 1, n - 1
        while left < right:
            s = l[i] + l[left] + l[right]
            if s == 0:
                return True
            elif s < 0:
                left += 1
            else:
                right -= 1
    return False
```