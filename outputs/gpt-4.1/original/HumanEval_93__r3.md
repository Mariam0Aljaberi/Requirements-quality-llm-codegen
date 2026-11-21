```python
def encode(message):
    # ASSUMPTION: Only letters (a-z, A-Z) are present in the message, as per the requirement.
    # ASSUMPTION: Vowels are 'a', 'e', 'i', 'o', 'u' and their uppercase counterparts.
    # ASSUMPTION: "2 places ahead" means in the standard alphabet, so 'a'->'c', 'e'->'g', etc.
    # ASSUMPTION: Swapping case is done before vowel replacement.
    # ASSUMPTION: If the vowel replacement results in another vowel, we do not recursively replace again.
    # ASSUMPTION: Only the original vowels are replaced, not the result of the replacement.

    vowels_lower = {'a', 'e', 'i', 'o', 'u'}
    vowels_upper = {'A', 'E', 'I', 'O', 'U'}

    # Helper function to get the letter 2 places ahead
    def shift_letter(c):
        # c is a single letter, already swapped in case
        if c.islower():
            return chr(((ord(c) - ord('a') + 2) % 26) + ord('a'))
        else:
            return chr(((ord(c) - ord('A') + 2) % 26) + ord('A'))

    # First, swap case
    swapped = message.swapcase()
    result = []

    for c in swapped:
        if c in vowels_lower or c in vowels_upper:
            # Replace vowel with letter 2 places ahead
            result.append(shift_letter(c))
        else:
            result.append(c)

    return ''.join(result)
```