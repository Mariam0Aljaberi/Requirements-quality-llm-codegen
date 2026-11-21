```python
def triples_sum_to_zero(l: list):
    # ASSUMPTION: "three elements at different indices whose values are all different" means the three values must be distinct (no duplicates)
    # ASSUMPTION: The list can contain negative, zero, and positive integers.
    # ASSUMPTION: If fewer than three elements, return False immediately.
    if len(l) < 3:
        return False

    n = len(l)
    # To ensure distinct values, we need to check triples where values are all different.
    # We'll use a triple nested loop with pruning since no constraints on performance are given.
    # Alternatively, we can use a hash-based approach for better performance.

    # For better performance, we can:
    # 1. Iterate over pairs (i, j)
    # 2. Compute needed third value = -(l[i] + l[j])
    # 3. Check if this value exists at an index k != i, j
    # 4. Ensure l[i], l[j], and l[k] are distinct values

    # Build a value to indices mapping for quick lookup
    val_to_indices = {}
    for idx, val in enumerate(l):
        val_to_indices.setdefault(val, []).append(idx)

    for i in range(n):
        for j in range(i + 1, n):
            if l[i] == l[j]:
                continue  # values must be distinct
            needed = -(l[i] + l[j])
            if needed in val_to_indices:
                for k in val_to_indices[needed]:
                    if k != i and k != j:
                        # Check distinctness of values
                        if needed != l[i] and needed != l[j]:
                            return True
    return False
```