```python
def encode(message):
    # ASSUMPTION: Only letters are present in the message, no spaces or punctuation.
    # ASSUMPTION: Vowels are 'a', 'e', 'i', 'o', 'u' and their uppercase counterparts.
    # ASSUMPTION: When replacing vowels, case is preserved after swapping case.
    # That is, first swap case, then replace vowels in the swapped-case message.
    # ASSUMPTION: The "letter that appears 2 places ahead" wraps around the alphabet if needed.
    # For example, 'y' + 2 -> 'a', 'z' + 2 -> 'b'.
    # ASSUMPTION: The replacement vowel letter is always lowercase, but since we swap case first,
    # the vowel to replace will be in swapped case, so we replace with the same case as the swapped vowel.

    vowels = 'aeiou'
    vowels_upper = vowels.upper()

    def shift_char(c):
        # Shift character c by 2 places forward in alphabet, wrapping around.
        # c is guaranteed to be a letter.
        base = ord('a') if c.islower() else ord('A')
        offset = ord(c) - base
        new_offset = (offset + 2) % 26
        return chr(base + new_offset)

    # Step 1: swap case
    swapped = message.swapcase()

    # Step 2: replace vowels with letter 2 places ahead
    result_chars = []
    for ch in swapped:
        if ch.lower() in vowels:
            # Replace vowel with letter 2 places ahead, preserving case
            replaced = shift_char(ch)
            result_chars.append(replaced)
        else:
            result_chars.append(ch)

    return ''.join(result_chars)
```