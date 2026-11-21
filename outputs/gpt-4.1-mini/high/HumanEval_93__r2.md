```python
def encode(message):
    # ASSUMPTION: Only English letters and spaces appear in the input.
    # ASSUMPTION: Vowels to replace are a, e, i, o, u in either case after case swap.
    # ASSUMPTION: Replacement letter is two positions after vowel in alphabet, wrapping from z to a if needed.
    # ASSUMPTION: Case of replacement letter matches the case after swapping.
    # ASSUMPTION: Spaces remain unchanged.

    def shift_char(c):
        # Shift character c two positions forward in alphabet, wrapping around.
        # c is guaranteed to be a letter.
        base = ord('A') if c.isupper() else ord('a')
        offset = ord(c) - base
        shifted_offset = (offset + 2) % 26
        return chr(base + shifted_offset)

    vowels = {'a', 'e', 'i', 'o', 'u'}
    result = []

    for ch in message:
        if ch == ' ':
            result.append(ch)
            continue
        swapped = ch.swapcase()
        if swapped.lower() in vowels:
            swapped = shift_char(swapped)
        result.append(swapped)

    return ''.join(result)
```