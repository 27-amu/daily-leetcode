# 93. Valid Palindrome

LeetCode 125 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/valid-palindrome)

## The question

Look only at letters and digits, and treat capital and small letters as the same. Return `True` if the text reads the same from both sides.

```text
Input:  s = "No, on!"
Answer: True
```

## The idea

Put one finger at the start and one at the end.

- If a finger is on a space or a symbol, move it on.
- Otherwise compare the two characters (both as small letters). If they are different, it is not a palindrome.
- If they are equal, move both fingers to the middle.

## See it step by step

![Step-by-step picture: Valid Palindrome](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Right was on "!". Not a letter, so skip it.
2. "N" and "n" are the same letter. Move both.
3. "o" and "o" are the same letter. Move both.
4. Left was on ",". Not a letter, so skip it.

Answer: True

</details>

## The code

```python
class Solution:
    def isPalindrome(self, s):
        left = 0
        right = len(s) - 1
        while left < right:
            if not s[left].isalnum():
                left += 1
            elif not s[right].isalnum():
                right -= 1
            elif s[left].lower() != s[right].lower():
                return False
            else:
                left += 1
                right -= 1
        return True
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each character is visited once.
- Memory: **O(1)** — only two indexes.

## Common mistake

Forgetting that digits count too. `isalnum()` is true for letters **and** digits; `isalpha()` is not.

---

[← Reverse String](../../06-two-pointers/092-reverse-string/) · [All 150 questions](../../README.md) · [Move Zeroes →](../../06-two-pointers/094-move-zeroes/)
