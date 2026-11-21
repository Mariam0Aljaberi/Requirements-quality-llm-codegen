```python
def triples_sum_to_zero(l: list):
    # ASSUMPTION: "three elements at different indices whose values are all different" means the three values must be distinct integers.
    # ASSUMPTION: The list can contain duplicates, but the three chosen elements must have distinct values.
    # ASSUMPTION: Return False if fewer than 3 elements.
    if len(l) < 3:
        return False

    n = len(l)
    # To ensure distinct values, we need to consider indices but also check values are distinct.
    # A straightforward approach is to check all triplets (i,j,k) with i<j<k,
    # verify values are distinct and sum to zero.

    # Since the list can be large, but no complexity constraints given,
    # we implement a O(n^3) solution for correctness.

    for i in range(n - 2):
        for j in range(i + 1, n - 1):
            if l[j] == l[i]:
                continue  # values must be distinct
            for k in range(j + 1, n):
                if l[k] == l[i] or l[k] == l[j]:
                    continue  # values must be distinct
                if l[i] + l[j] + l[k] == 0:
                    return True
    return False
```