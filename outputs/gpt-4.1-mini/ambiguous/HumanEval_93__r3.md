```python
def encode(message):
    # ASSUMPTION: Only English letters and spaces appear in the input.
    # ASSUMPTION: Vowels to replace after case swap are a, e, i, o, u in either case.
    # ASSUMPTION: Replacement letter is two places forward in the alphabet, wrapping around if needed.
    # ASSUMPTION: Case of the replaced vowel letter is the case after swapping.
    # ASSUMPTION: Spaces remain unchanged.

    def shift_char(c):
        # Shift character c two places forward in alphabet, wrapping around.
        # c is guaranteed to be a letter.
        if c.islower():
            base = ord('a')
            return chr(base + (ord(c) - base + 2) % 26)
        else:
            base = ord('A')
            return chr(base + (ord(c) - base + 2) % 26)

    vowels = {'a', 'e', 'i', 'o', 'u'}
    result = []

    for ch in message:
        if ch == ' ':
            result.append(ch)
            continue

        swapped = ch.swapcase()
        # Check if swapped character is a vowel (lower or upper)
        if swapped.lower() in vowels:
            replaced = shift_char(swapped)
            result.append(replaced)
        else:
            result.append(swapped)

    return ''.join(result)
```