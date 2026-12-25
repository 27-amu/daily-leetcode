# 65. Find the Index of the First Occurrence in a String

LeetCode 28 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string)

## The question

Find the word `needle` inside the text `haystack`. Return the index where it starts the first time, or `-1` if it is not there.

```text
Input:  haystack = "hello", needle = "ll"
Answer: 2
```

## The idea

Slide `needle` along the text like a ruler. At each starting place cut out a piece of the same length and compare it.

`haystack[i : i + size]` cuts out `size` letters, starting at `i`.

## See it step by step

![Step-by-step picture: Find the Index of the First Occurrence in a String](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Start at 0: "he" is not "ll".
2. Start at 1: "el" is not "ll".
3. Start at 2: "ll" is "ll". Found it!

Answer: 2

</details>

## The code

```python
class Solution:
    def strStr(self, haystack, needle):
        size = len(needle)
        for i in range(len(haystack) - size + 1):
            piece = haystack[i : i + size]
            if piece == needle:
                return i
        return -1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n × m)** — n starting places, and each time we compare m letters.
- Memory: **O(m)** — the piece we cut out.

## Common mistake

Stopping one place too early. The last start is `len(haystack) - size`, so `range` needs `+ 1`.

---

[← Longest Common Prefix](../../04-strings/064-longest-common-prefix/) · [All 150 questions](../../README.md) · [Replace All Digits with Characters →](../../04-strings/066-replace-all-digits-with-characters/)
