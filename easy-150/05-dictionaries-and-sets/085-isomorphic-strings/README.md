# 85. Isomorphic Strings

LeetCode 205 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/isomorphic-strings)

## The question

Can you change the letters of `s` to get `t`? Every letter must always change to the **same** letter, and two different letters may not change to the same one. `"egg"` → `"add"` works.

```text
Input:  s = "egg", t = "add"
Answer: True
```

## The idea

Go through both words together and write down the rules:

- `forward`: which letter of `t` belongs to a letter of `s`
- `back`: which letter of `s` belongs to a letter of `t`

If a letter already has a rule and the new pair breaks it, return `False`.

## See it step by step

![Step-by-step picture: Isomorphic Strings](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Pair 1: "e" becomes "a". The rule fits.
2. Pair 2: "g" becomes "d". The rule fits.
3. Pair 3: "g" becomes "d". The rule fits.

Answer: True

</details>

## The code

```python
class Solution:
    def isIsomorphic(self, s, t):
        forward = {}
        back = {}
        for i in range(len(s)):
            a = s[i]
            b = t[i]
            if forward.get(a, b) != b or back.get(b, a) != a:
                return False
            forward[a] = b
            back[b] = a
        return True
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through both words.
- Memory: **O(1)** — the number of different characters is limited.

## Common mistake

Using only one dictionary. `"badc"` → `"baba"` looks fine in one direction, but it is wrong.

---

[← Sum of Unique Elements](../../05-dictionaries-and-sets/084-sum-of-unique-elements/) · [All 150 questions](../../README.md) · [Missing Number →](../../05-dictionaries-and-sets/086-missing-number/)
