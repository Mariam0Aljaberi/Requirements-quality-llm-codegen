```python
def encode(message):
    # ASSUMPTION: Only letters are present in the message, no spaces or punctuation.
    # ASSUMPTION: Vowels are 'a', 'e', 'i', 'o', 'u' and their uppercase counterparts.
    # ASSUMPTION: When replacing vowels, case is preserved after swapping case.
    # ASSUMPTION: The letter that appears 2 places ahead wraps around the alphabet if needed.
    # For example, 'u' -> 'w', 'U' -> 'W'.
    
    def shift_char(c):
        # Shift character c by 2 places in alphabet, preserving case
        if c.islower():
            base = ord('a')
        else:
            base = ord('A')
        # position in alphabet 0-25
        pos = ord(c) - base
        new_pos = (pos + 2) % 26
        return chr(base + new_pos)
    
    vowels = {'a', 'e', 'i', 'o', 'u'}
    result = []
    for ch in message:
        # swap case
        swapped = ch.swapcase()
        # check if swapped is vowel
        if swapped.lower() in vowels:
            # replace vowel with letter 2 places ahead
            replaced = shift_char(swapped)
            result.append(replaced)
        else:
            result.append(swapped)
    return ''.join(result)
```