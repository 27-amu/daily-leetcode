# 4. Find the Maximum Achievable Number

LeetCode 2769 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/find-the-maximum-achievable-number)

## The question

You get `num` and `t`. You want to pick a number `x` as **big** as possible so that `x` can become equal to `num`. You have `t` moves. In one move you change `x` by 1 (up or down) **and** change `num` by 1 (up or down).

```text
Input:  num = 4, t = 3
Answer: 10
```

## The idea

Think of two people walking towards each other. `x` starts far above `num`.

- In one move `x` goes down by 1 and `num` goes up by 1.
- So the gap gets smaller by **2** in every move.
- With `t` moves you can close a gap of `2 * t`.

So the biggest start for `x` is `num + 2 * t`.

## See it step by step

![Step-by-step picture: Find the Maximum Achievable Number](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Each move closes the gap by 2. With 3 moves we can close a gap of 6.
2. So x can start 6 above 4. That is 10.

Answer: 10

</details>

## The code

```python
class Solution:
    def theMaximumAchievableX(self, num, t):
        gap = 2 * t
        return num + gap
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(1)** — one line of maths.
- Memory: **O(1)** — nothing extra is stored.

## Common mistake

Adding only `t`. Remember that `num` moves too, so each move counts twice.

---

[← Smallest Even Multiple](../../01-first-steps/003-smallest-even-multiple/) · [All 150 questions](../../README.md) · [Calculate Delayed Arrival Time →](../../01-first-steps/005-calculate-delayed-arrival-time/)
