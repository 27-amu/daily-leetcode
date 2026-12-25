# 78. First Unique Character in a String

LeetCode 387 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/first-unique-character-in-a-string)

## The question

Find the first letter that appears **only once** in the string. Return its index, or `-1` if there is none.

```text
Input:  s = "aabcb"
Answer: 3
```

## The idea

You cannot know if a letter is unique until you have seen the whole string. So walk **two times**:

1. First walk: count every letter.
2. Second walk: return the first index where the count is 1.

## See it step by step

![Step-by-step picture: First Unique Character in a String](steps.svg)

<details>
<summary>The same steps as text</summary>

1. First walk: count every letter.
2. "a" appears 2 times. Go on.
3. "a" appears 2 times. Go on.
4. "b" appears 2 times. Go on.
5. "c" appears 1 time. This is the answer!

Answer: 3

</details>

## The code

```python
class Solution:
    def firstUniqChar(self, s):
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for i in range(len(s)):
            if count[s[i]] == 1:
                return i
        return -1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — two walks are still O(n).
- Memory: **O(1)** — at most 26 letters.

## Common mistake

Looping over the dictionary and returning the letter. The question wants the **index** in the string.

---

[← Ransom Note](../../05-dictionaries-and-sets/077-ransom-note/) · [All 150 questions](../../README.md) · [Find the Difference →](../../05-dictionaries-and-sets/079-find-the-difference/)
