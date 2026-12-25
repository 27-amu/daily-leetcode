# 79. Find the Difference

LeetCode 389 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/find-the-difference)

## The question

`t` was made from `s` by mixing the letters and adding **one more letter**. Return the added letter.

```text
Input:  s = "abcd", t = "dbeca"
Answer: "e"
```

## The idea

Count the letters of `s`. Then go through `t` and take each letter away. The first letter you cannot take away is the new one.

## See it step by step

![Step-by-step picture: Find the Difference](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Count the letters of "abcd".
2. Take one "d" away. 0 left.
3. Take one "b" away. 0 left.
4. No "e" is left. So "e" is the added letter!

Answer: "e"

</details>

## The code

```python
class Solution:
    def findTheDifference(self, s, t):
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for ch in t:
            if count.get(ch, 0) == 0:
                return ch
            count[ch] -= 1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through each string.
- Memory: **O(1)** — at most 26 letters.

## Common mistake

Checking only `ch not in s`. If the added letter was already in `s`, like `"a"` and `"aa"`, you miss it.

---

[← First Unique Character in a String](../../05-dictionaries-and-sets/078-first-unique-character-in-a-string/) · [All 150 questions](../../README.md) · [Intersection of Two Arrays →](../../05-dictionaries-and-sets/080-intersection-of-two-arrays/)
