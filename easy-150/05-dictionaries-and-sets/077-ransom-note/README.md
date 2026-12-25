# 77. Ransom Note

LeetCode 383 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/ransom-note)

## The question

You want to write `ransomNote` by cutting letters out of `magazine`. Each letter can be used only once. Return `True` if it is possible.

```text
Input:  ransomNote = "aab", magazine = "acab"
Answer: True
```

## The idea

The magazine is your shop.

1. Count how many of each letter the shop has.
2. For each letter of the note, take one from the shop. If the shop has none left, return `False`.

It is almost the same as *Valid Anagram*, but here it is fine if letters are left over.

## See it step by step

![Step-by-step picture: Ransom Note](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Count the letters in the magazine "acab".
2. We need "a". Take one. 1 left.
3. We need "a". Take one. 0 left.
4. We need "b". Take one. 0 left.

Answer: True

</details>

## The code

```python
class Solution:
    def canConstruct(self, ransomNote, magazine):
        shop = {}
        for ch in magazine:
            shop[ch] = shop.get(ch, 0) + 1
        for i in range(len(ransomNote)):
            ch = ransomNote[i]
            if shop.get(ch, 0) == 0:
                return False
            shop[ch] -= 1
        return True
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n + m)** — read the magazine once and the note once.
- Memory: **O(1)** — at most 26 letters.

## Common mistake

Only checking if the letter **exists** in the magazine. `"aa"` needs two a's, not one.

---

[← Valid Anagram](../../05-dictionaries-and-sets/076-valid-anagram/) · [All 150 questions](../../README.md) · [First Unique Character in a String →](../../05-dictionaries-and-sets/078-first-unique-character-in-a-string/)
