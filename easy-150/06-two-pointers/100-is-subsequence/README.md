# 100. Is Subsequence

LeetCode 392 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/is-subsequence)

## The question

Return `True` if you can get `s` by **removing** some letters from `t` without changing the order. `"ace"` is inside `"abcde"`. `"aec"` is not.

```text
Input:  s = "ace", t = "abcde"
Answer: True
```

## The idea

Think of a checklist. `s` is the list of letters you need, in order.

- `i` points to the next letter you need.
- Walk through `t`. When you see the letter you need, tick it off and move `i`.

If you ticked off everything, the answer is `True`.

## See it step by step

![Step-by-step picture: Is Subsequence](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Found "a"! Tick it off.
2. We need "c", but this is "b". Go on.
3. Found "c"! Tick it off.
4. We need "e", but this is "d". Go on.
5. Found "e"! Tick it off.

Answer: True

</details>

## The code

```python
class Solution:
    def isSubsequence(self, s, t):
        i = 0
        for j in range(len(t)):
            if i < len(s) and s[i] == t[j]:
                i += 1
        return i == len(s)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through t.
- Memory: **O(1)** — two indexes.

## Common mistake

Checking only if all letters are **in** `t`. The order matters too.

---

[← Sort Array By Parity](../../06-two-pointers/099-sort-array-by-parity/) · [All 150 questions](../../README.md) · [Reverse Vowels of a String →](../../06-two-pointers/101-reverse-vowels-of-a-string/)
