```python
def encode(message):
    # ASSUMPTION: Only English letters and spaces are expected, but any other characters remain unchanged.
    # ASSUMPTION: The vowel shift wraps within the alphabet (e.g., 'y' is not vowel, so no wrap needed).
    # ASSUMPTION: Case is preserved after vowel shift (uppercase vowels map to uppercase shifted letters).
    vowels_lower = {'a', 'e', 'i', 'o', 'u'}
    vowels_upper = {'A', 'E', 'I', 'O', 'U'}

    def shift_char(c):
        # Shift character c two places forward in alphabet, preserving case
        if 'a' <= c <= 'z':
            shifted = chr((ord(c) - ord('a') + 2) % 26 + ord('a'))
            return shifted
        elif 'A' <= c <= 'Z':
            shifted = chr((ord(c) - ord('A') + 2) % 26 + ord('A'))
            return shifted
        else:
            return c

    result = []
    for ch in message:
        if ch.isalpha():
            swapped = ch.swapcase()
            if swapped in vowels_lower or swapped in vowels_upper:
                swapped = shift_char(swapped)
            result.append(swapped)
        else:
            # spaces and other chars unchanged
            result.append(ch)
    return ''.join(result)
```