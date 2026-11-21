```python
def encode(message):
    # ASSUMPTION: Only English letters (A-Z, a-z) and spaces are present in the input string.
    # ASSUMPTION: Vowels are 'a', 'e', 'i', 'o', 'u' (case-insensitive).
    # ASSUMPTION: After swapping case, vowels are identified in their new case.
    # ASSUMPTION: When replacing a vowel, the replacement letter is two positions after it in the alphabet,
    #             wrapping around if necessary (e.g., 'y' after 'w', but vowels are only up to 'u').
    # ASSUMPTION: The replacement letter keeps the case produced by the first step (after swapcase).
    # ASSUMPTION: Spaces are left unchanged.

    vowels_lower = {'a', 'e', 'i', 'o', 'u'}
    vowels_upper = {'A', 'E', 'I', 'O', 'U'}

    def shift_letter(c):
        # Shift c by 2 positions in the alphabet, wrapping around if necessary, preserving case.
        if 'a' <= c <= 'z':
            return chr(((ord(c) - ord('a') + 2) % 26) + ord('a'))
        elif 'A' <= c <= 'Z':
            return chr(((ord(c) - ord('A') + 2) % 26) + ord('A'))
        else:
            return c  # Should not happen for vowels

    result = []
    for ch in message:
        if ch == ' ':
            result.append(' ')
        elif ch.isalpha():
            swapped = ch.swapcase()
            if swapped in vowels_lower or swapped in vowels_upper:
                result.append(shift_letter(swapped))
            else:
                result.append(swapped)
        else:
            # ASSUMPTION: Ignore any non-letter, non-space characters (should not occur per requirement)
            pass
    return ''.join(result)
```