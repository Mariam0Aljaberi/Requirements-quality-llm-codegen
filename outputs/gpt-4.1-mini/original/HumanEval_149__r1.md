```python
def sorted_list_sum(lst):
    # ASSUMPTION: Since all words have the same length, filtering out odd length words means either all or none remain.
    # ASSUMPTION: If all words have odd length, the result will be an empty list.
    # Filter out strings with odd length
    filtered = [word for word in lst if len(word) % 2 == 0]
    # Sort by length (all same length) and then alphabetically
    # Since all lengths are the same, sorting by length is trivial but done for completeness
    return sorted(filtered, key=lambda x: (len(x), x))
```