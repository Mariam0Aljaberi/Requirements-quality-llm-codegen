```python
def encode(message):
    # ASSUMPTION: Only vowels a, e, i, o, u (both cases) are replaced.
    # ASSUMPTION: Replacement is by shifting the vowel two letters forward in the alphabet.
    # ASSUMPTION: Case of the vowel is preserved.
    # ASSUMPTION: Consonants and spaces remain unchanged.
    # ASSUMPTION: Input contains only English letters and spaces.
    # ASSUMPTION: Empty string returns empty string.

    vowels_lower = {'a', 'e', 'i', 'o', 'u'}
    vowels_upper = {'A', 'E', 'I', 'O', 'U'}

    def shift_char(c):
        if c in vowels_lower:
            # shift two letters forward, wrap if needed
            shifted = chr(((ord(c) - ord('a') + 2) % 26) + ord('a'))
            return shifted
        elif c in vowels_upper:
            shifted = chr(((ord(c) - ord('A') + 2) % 26) + ord('A'))
            return shifted
        else:
            return c

    return ''.join(shift_char(c) for c in message)
```