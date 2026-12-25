# 101. Reverse Vowels of a String

LeetCode 345 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/reverse-vowels-of-a-string)

## The question

Turn around only the **vowels** (a, e, i, o, u, small or capital). All other letters stay where they are.

```text
Input:  s = "hello"
Answer: "holle"
```

## The idea

Like *Reverse String*, but the fingers skip every letter that is not a vowel.

1. Move `left` to the next vowel.
2. Move `right` to the next vowel.
3. Swap them and go on.

A string cannot be changed, so turn it into a list first and join it at the end.

## See it step by step

![Step-by-step picture: Reverse Vowels of a String](steps.svg)

<details>
<summary>The same steps as text</summary>

1. "h" is not a vowel. Move the left finger on.
2. Both are vowels. Swap "e" and "o".
3. "l" is not a vowel. Move the left finger on.

Answer: "holle"

</details>

## The code

```python
class Solution:
    def reverseVowels(self, s):
        letters = list(s)
        left = 0
        right = len(s) - 1
        while left < right:
            if letters[left] not in "aeiouAEIOU":
                left += 1
            elif letters[right] not in "aeiouAEIOU":
                right -= 1
            else:
                letters[left], letters[right] = letters[right], letters[left]
                left += 1
                right -= 1
        return "".join(letters)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each letter is visited once.
- Memory: **O(n)** — the list of letters.

## Common mistake

Forgetting the capital vowels.

---

[← Is Subsequence](../../06-two-pointers/100-is-subsequence/) · [All 150 questions](../../README.md) · [Find First Palindromic String in the Array →](../../06-two-pointers/102-find-first-palindromic-string-in-the-array/)
