# 102. Find First Palindromic String in the Array

LeetCode 2108 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/find-first-palindromic-string-in-the-array)

## The question

Return the first word in the list that is a palindrome (reads the same from both sides). If there is none, return `""`.

```text
Input:  words = ["abc", "car", "ada", "racecar"]
Answer: "ada"
```

## The idea

For each word, compare it with its reversed copy: `word == word[::-1]`. Return the first one that matches.

`return` stops the function at once, so the later words are not checked.

## See it step by step

![Step-by-step picture: Find First Palindromic String in the Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. "abc" backwards is "cba". Different.
2. "car" backwards is "rac". Different.
3. "ada" backwards is "ada". The same! Return it.

Answer: "ada"

</details>

## The code

```python
class Solution:
    def firstPalindrome(self, words):
        for word in words:
            if word == word[::-1]:
                return word
        return ""
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(total letters)** — each word is read once or twice.
- Memory: **O(m)** — the reversed copy of one word.

## Common mistake

Returning `None` when nothing is found. The question wants an empty string.

---

[← Reverse Vowels of a String](../../06-two-pointers/101-reverse-vowels-of-a-string/) · [All 150 questions](../../README.md) · [Maximum Average Subarray I →](../../07-window-sorting-greedy/103-maximum-average-subarray-i/)
