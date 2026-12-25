# 89. Longest Palindrome

LeetCode 409 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/longest-palindrome)

## The question

You get a bag of letters. How long is the **longest palindrome** you can build with them? (A palindrome reads the same from both sides, like `"abcba"`.)

```text
Input:  s = "abccccdd"
Answer: 7
```

## The idea

In a palindrome every letter on the left has a twin on the right. So letters are used in **pairs**.

- For each letter, use as many pairs as you can: `count // 2 * 2`.
- If any letter is left over, you can put **one** of them in the middle.

## See it step by step

![Step-by-step picture: Longest Palindrome](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Count each letter.
2. "a" appears 1 time: use 0. Length: 0
3. "b" appears 1 time: use 0. Length: 0
4. "c" appears 4 times: use 4. Length: 4
5. "d" appears 2 times: use 2. Length: 6
6. Some letters are left. Put one in the middle. Length: 7

Answer: 7

</details>

## The code

```python
class Solution:
    def longestPalindrome(self, s):
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        length = 0
        for ch in count:
            length += count[ch] // 2 * 2
        if length < len(s):
            length += 1
        return length
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk to count, one to add.
- Memory: **O(1)** — at most 52 different letters.

## Common mistake

Adding a middle letter for **every** odd count. Only one letter can be in the middle.

---

[← Contains Duplicate II](../../05-dictionaries-and-sets/088-contains-duplicate-ii/) · [All 150 questions](../../README.md) · [First Letter to Appear Twice →](../../05-dictionaries-and-sets/090-first-letter-to-appear-twice/)
