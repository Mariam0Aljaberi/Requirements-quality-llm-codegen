```python
def encode(message):
    # ASSUMPTION: Only English letters (a-z, A-Z) and spaces are present in the input string.
    # ASSUMPTION: Only the vowels a, e, i, o, u (both lowercase and uppercase) are to be replaced.
    # ASSUMPTION: The replacement is always the letter two positions later in the alphabet, wrapping is not needed since all vowels are far from 'z'/'Z'.
    # ASSUMPTION: Spaces and consonants are left unchanged.
    # ASSUMPTION: The function returns an empty string if the input is empty.

    # Mapping of vowels to their replacements, preserving case
    vowel_map = {
        'a': 'c',
        'e': 'g',
        'i': 'k',
        'o': 'q',
        'u': 'w',
        'A': 'C',
        'E': 'G',
        'I': 'K',
        'O': 'Q',
        'U': 'W'
    }

    result = []
    for ch in message:
        if ch in vowel_map:
            result.append(vowel_map[ch])
        else:
            result.append(ch)
    return ''.join(result)
```