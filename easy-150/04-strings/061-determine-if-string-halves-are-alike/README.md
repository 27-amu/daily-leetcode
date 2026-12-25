# 61. Determine if String Halves Are Alike

LeetCode 1704 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/determine-if-string-halves-are-alike)

## The question

The string has an even length. Cut it in the middle. Return `True` if both halves have the **same number of vowels** (a, e, i, o, u, small or capital).

```text
Input:  s = "book"
Answer: True
```

## The idea

You could count two numbers, but one is enough:

- vowel in the left half → add 1
- vowel in the right half → take away 1

If the result is 0, both halves have equally many.

## See it step by step

![Step-by-step picture: Determine if String Halves Are Alike](steps.svg)

<details>
<summary>The same steps as text</summary>

1. "b" is not a vowel. Skip it.
2. "o" is a vowel in the left half: add 1.
3. "o" is a vowel in the right half: take away 1.
4. "k" is not a vowel. Skip it.

Answer: True

</details>

## The code

```python
class Solution:
    def halvesAreAlike(self, s):
        half = len(s) // 2
        difference = 0
        for i in range(len(s)):
            if s[i] in "aeiouAEIOU":
                if i < half:
                    difference += 1
                else:
                    difference -= 1
        return difference == 0
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the string.
- Memory: **O(1)** — one number.

## Common mistake

Forgetting the capital vowels.

---

[← Score of a String](../../04-strings/060-score-of-a-string/) · [All 150 questions](../../README.md) · [Merge Strings Alternately →](../../04-strings/062-merge-strings-alternately/)
