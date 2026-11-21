```python
def encode(message):
    # ASSUMPTION: Only letters are present in the message, no spaces or punctuation.
    # ASSUMPTION: Vowels are 'a', 'e', 'i', 'o', 'u' and their uppercase counterparts.
    # ASSUMPTION: When replacing vowels, case is preserved after swapping case.
    # ASSUMPTION: The "letter that appears 2 places ahead" wraps around from 'z' to 'a'.
    vowels = 'aeiou'
    vowels_upper = vowels.upper()
    
    def shift_char(c):
        # Shift character c by 2 positions in alphabet, wrapping around
        # c is guaranteed to be a letter
        base = ord('a') if c.islower() else ord('A')
        offset = ord(c) - base
        shifted = (offset + 2) % 26
        return chr(base + shifted)
    
    result = []
    for ch in message:
        # Swap case
        swapped = ch.lower() if ch.isupper() else ch.upper()
        # Check if swapped character is vowel
        if swapped.lower() in vowels:
            # Replace vowel with letter 2 places ahead, preserving case
            replaced = shift_char(swapped)
            result.append(replaced)
        else:
            result.append(swapped)
    return ''.join(result)
```