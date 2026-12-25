# 92. Reverse String

LeetCode 344 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/reverse-string)

## The question

You get a list of letters. Turn it around **in place**: change the same list, do not build a new one.

```text
Input:  s = ["h", "e", "l", "l", "o"]
Answer: ["o", "l", "l", "e", "h"]
```

## The idea

Put one finger on the first letter (`left`) and one on the last (`right`).

1. Swap the two letters.
2. Move both fingers one step towards the middle.
3. Stop when they meet.

This is the **two pointers** pattern. You will use it in most of the next problems.

## See it step by step

![Step-by-step picture: Reverse String](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Swap: "h" and "o" change places.
2. Swap: "e" and "l" change places.

Answer: \["o", "l", "l", "e", "h"\]

</details>

## The code

```python
class Solution:
    def reverseString(self, s):
        left = 0
        right = len(s) - 1
        while left < right:
            s[left], s[right] = s[right], s[left]
            left += 1
            right -= 1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — we do n / 2 swaps.
- Memory: **O(1)** — no new list, only two indexes.

## Common mistake

Returning a new list like `s[::-1]`. LeetCode checks the **original** list here.

---

[← Destination City](../../05-dictionaries-and-sets/091-destination-city/) · [All 150 questions](../../README.md) · [Valid Palindrome →](../../06-two-pointers/093-valid-palindrome/)
