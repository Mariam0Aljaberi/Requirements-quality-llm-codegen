```python
def encode(message):
    # ASSUMPTION: Only English letters (A-Z, a-z) and spaces are present in the input string.
    # ASSUMPTION: After swapping case, vowels are identified as 'a', 'e', 'i', 'o', 'u' (lowercase) and 'A', 'E', 'I', 'O', 'U' (uppercase).
    # ASSUMPTION: "Two places away" means moving forward in the alphabet, wrapping around if necessary (e.g., 'y' + 2 -> 'a').
    # ASSUMPTION: The replacement letter keeps the case produced by the first step (after swapcase).
    # ASSUMPTION: Spaces are left unchanged.

    def shift_letter(c, shift):
        # Helper to shift a letter by 'shift' positions, wrapping around, preserving case
        if c.islower():
            base = ord('a')
            return chr((ord(c) - base + shift) % 26 + base)
        elif c.isupper():
            base = ord('A')
            return chr((ord(c) - base + shift) % 26 + base)
        else:
            return c  # Should not happen

    vowels_lower = {'a', 'e', 'i', 'o', 'u'}
    vowels_upper = {'A', 'E', 'I', 'O', 'U'}

    swapped = message.swapcase()
    result = []

    for c in swapped:
        if c == ' ':
            result.append(c)
        elif c in vowels_lower or c in vowels_upper:
            result.append(shift_letter(c, 2))
        else:
            result.append(c)

    return ''.join(result)
```