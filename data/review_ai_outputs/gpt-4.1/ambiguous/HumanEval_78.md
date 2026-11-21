**1. List every defect you find. For each defect give: the characteristic it violates, the exact phrase, and why it is a problem.**

---

**a. Unambiguous**

- **Phrase:** "how many of the digits of num are prime"
- **Problem:** It is unclear whether "digits" refers only to decimal digits (0-9) or to all characters in the string (e.g., if num contains non-digit characters). Also, "prime" is not defined: does it refer to the mathematical primes among digits (2, 3, 5, 7), or something else?  
- **Characteristic violated:** Unambiguous

---

**b. Complete**

- **Phrase:** "num may be empty"
- **Problem:** It does not specify what should happen if num contains non-digit characters (e.g., letters, symbols). Should these be ignored, cause an error, or be treated in some other way?  
- **Characteristic violated:** Complete

---

**c. Consistent**

- **Phrase:** "The function takes a string num; num may be empty."
- **Problem:** The function signature is `def hex_key(num):` but the requirement does not specify the type of `num` beyond "string". If the function is called with a non-string, is that allowed?  
- **Characteristic violated:** Consistent

---

**d. Singular**

- **Phrase:** "how many of the digits of num are prime. Every occurrence shall be counted."
- **Problem:** The requirement is mostly singular, but the ambiguity about what constitutes a "digit" and what is "prime" means there are multiple possible interpretations.  
- **Characteristic violated:** Singular

---

**e. Verifiable**

- **Phrase:** "how many of the digits of num are prime"
- **Problem:** Because of the ambiguity about what is a "digit" and what is "prime", it is not possible to verify if an implementation is correct.  
- **Characteristic violated:** Verifiable

---

**2. Propose a rewritten requirement that fixes the defects. Where information is missing, choose the most likely intended behaviour and mark each such choice with [ASSUMED].**

---

**Rewritten Requirement:**

The function shall take a single argument, `num`, which is a string. If `num` is an empty string, the function shall return 0. Otherwise, the function shall examine each character in `num`. For each character that is a decimal digit ('0' through '9'), the function shall determine if the digit represents a prime number (i.e., 2, 3, 5, or 7). The function shall return the total count of such prime digits found in `num`. Characters in `num` that are not decimal digits shall be ignored [ASSUMED]. If `num` is not a string, the function shall raise a TypeError [ASSUMED].

---

**Notes on [ASSUMED] choices:**
- Ignoring non-digit characters is a common approach for such problems.
- Raising a TypeError for non-string input is standard Python practice.