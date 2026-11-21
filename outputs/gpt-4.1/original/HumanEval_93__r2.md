```python
def encode(message):
    # ASSUMPTION: Only letters (a-z, A-Z) are present in the message, as per the requirement.
    # ASSUMPTION: Vowels are 'a', 'e', 'i', 'o', 'u' and their uppercase counterparts.
    # ASSUMPTION: "2 places ahead" means in the alphabet, so 'a'->'c', 'e'->'g', etc.
    # ASSUMPTION: Swapping case is done before vowel replacement.
    # ASSUMPTION: If a vowel is near the end of the alphabet, wrap-around is not required since 'u'->'w' and 'U'->'W' are within bounds.

    vowels_lower = {'a', 'e', 'i', 'o', 'u'}
    vowels_upper = {'A', 'E', 'I', 'O', 'U'}

    def shift_char(c):
        # Helper to shift a character by 2 in the alphabet, preserving case
        if c.islower():
            return chr(((ord(c) - ord('a') + 2) % 26) + ord('a'))
        else:
            return chr(((ord(c) - ord('A') + 2) % 26) + ord('A'))

    # Step 1: Swap case
    swapped = message.swapcase()

    # Step 2: Replace vowels with letter 2 ahead
    result = []
    for ch in swapped:
        if ch in vowels_lower or ch in vowels_upper:
            result.append(shift_char(ch))
        else:
            result.append(ch)
    return ''.join(result)
```