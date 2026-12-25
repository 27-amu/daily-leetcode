# 76. Valid Anagram

LeetCode 242 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/valid-anagram)

## The question

Return `True` if `t` uses exactly the same letters as `s`, the same number of times, only in another order. Example: `"listen"` and `"silent"`.

```text
Input:  s = "noon", t = "onno"
Answer: True
```

## The idea

Imagine a box for each letter.

1. Go through `s` and put one stone in the box of each letter.
2. Go through `t` and take one stone out of the box of each letter.

If you need a stone and the box is empty, the words do not match.

## See it step by step

![Step-by-step picture: Valid Anagram](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Count the letters of "noon".
2. Take one "o" out. 1 left.
3. Take one "n" out. 1 left.
4. Take one "n" out. 0 left.
5. Take one "o" out. 0 left.

Answer: True

</details>

## The code

```python
class Solution:
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        count = {}
        for ch in s:
            count[ch] = count.get(ch, 0) + 1
        for i in range(len(t)):
            if count.get(t[i], 0) == 0:
                return False
            count[t[i]] -= 1
        return True
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through each word.
- Memory: **O(1)** — at most 26 letters in the dictionary.

## Common mistake

Forgetting to compare the lengths. `"ab"` and `"a"` must give `False`.

---

[← Two Sum](../../05-dictionaries-and-sets/075-two-sum/) · [All 150 questions](../../README.md) · [Ransom Note →](../../05-dictionaries-and-sets/077-ransom-note/)
