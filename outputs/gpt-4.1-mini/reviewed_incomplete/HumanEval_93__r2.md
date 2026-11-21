```python
def encode(message):
    # ASSUMPTION: Only English letters and spaces are present in the input.
    # ASSUMPTION: Vowels to replace are a, e, i, o, u in both cases.
    # ASSUMPTION: Replacement is done by shifting the vowel two letters forward in the alphabet,
    # keeping the case. For example, 'a' -> 'c', 'u' -> 'w', 'A' -> 'C', 'U' -> 'W'.
    # ASSUMPTION: If the vowel is near the end of the alphabet, wrap around is not needed because vowels are well within range.
    # ASSUMPTION: Spaces and consonants remain unchanged.
    vowels_lower = {'a', 'e', 'i', 'o', 'u'}
    vowels_upper = {'A', 'E', 'I', 'O', 'U'}
    
    def shift_char(c):
        if c in vowels_lower:
            # shift two letters forward in lowercase alphabet
            return chr(ord(c) + 2)
        elif c in vowels_upper:
            # shift two letters forward in uppercase alphabet
            return chr(ord(c) + 2)
        else:
            return c
    
    return ''.join(shift_char(c) for c in message)
```