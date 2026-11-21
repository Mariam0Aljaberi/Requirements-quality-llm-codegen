```python
def encode(message):
    # ASSUMPTION: Only English letters and spaces appear in the input.
    # ASSUMPTION: Vowels to replace after case swap are a, e, i, o, u in either case.
    # ASSUMPTION: Replacement letter is two positions after the vowel in the alphabet, wrapping around if needed.
    # ASSUMPTION: Case of the replaced letter matches the case after swapping.
    # ASSUMPTION: Spaces remain unchanged.

    def shift_char(c):
        # Shift character c two positions forward in alphabet, wrapping around.
        # c is guaranteed to be a letter.
        if c.islower():
            base = ord('a')
        else:
            base = ord('A')
        offset = ord(c) - base
        new_offset = (offset + 2) % 26
        return chr(base + new_offset)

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