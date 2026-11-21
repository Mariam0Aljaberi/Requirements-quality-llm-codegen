```python
def encode(message):
    # ASSUMPTION: Only English letters and spaces appear in the input.
    # ASSUMPTION: Vowels to replace after case swap are a, e, i, o, u in either case.
    # ASSUMPTION: Replacement letter is two positions after the vowel in the alphabet, wrapping around if needed.
    # ASSUMPTION: Case of the replacement letter matches the case after swapping.
    # ASSUMPTION: Spaces remain unchanged.

    def shift_char(c):
        # Shift character c two positions forward in alphabet, wrapping around.
        # c is guaranteed to be a letter.
        base = ord('A') if c.isupper() else ord('a')
        pos = ord(c) - base
        pos = (pos + 2) % 26
        return chr(base + pos)

    vowels = {'a', 'e', 'i', 'o', 'u'}
    result = []

    for ch in message:
        if ch == ' ':
            result.append(ch)
            continue

        # Swap case
        swapped = ch.lower() if ch.isupper() else ch.upper()

        # Check if vowel after swap (in lowercase)
        if swapped.lower() in vowels:
            # Replace with letter two positions after, keeping swapped case
            replaced = shift_char(swapped)
            result.append(replaced)
        else:
            result.append(swapped)

    return ''.join(result)
```