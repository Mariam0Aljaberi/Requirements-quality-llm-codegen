```python
def encode(message):
    # ASSUMPTION: Only vowels a, e, i, o, u (both lowercase and uppercase) are replaced.
    # ASSUMPTION: Replacement letter is two positions after the vowel in the alphabet, wrapping around if needed.
    # ASSUMPTION: Case of the vowel is preserved in the replacement.
    # ASSUMPTION: Spaces remain unchanged.
    vowels_lower = 'aeiou'
    vowels_upper = 'AEIOU'
    result = []

    for ch in message:
        if ch in vowels_lower:
            # find position in alphabet (0-based)
            pos = ord(ch) - ord('a')
            # add 2 and wrap around if beyond 'z'
            new_pos = (pos + 2) % 26
            new_char = chr(ord('a') + new_pos)
            result.append(new_char)
        elif ch in vowels_upper:
            pos = ord(ch) - ord('A')
            new_pos = (pos + 2) % 26
            new_char = chr(ord('A') + new_pos)
            result.append(new_char)
        else:
            # leave consonants and spaces unchanged
            result.append(ch)

    return ''.join(result)
```