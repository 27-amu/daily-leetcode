# 10. Count Odd Numbers in an Interval Range

LeetCode 1523 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/count-odd-numbers-in-an-interval-range)

## The question

Count how many odd numbers there are from `low` to `high`. Both ends are included.

```text
Input:  low = 3, high = 7
Answer: 3
```

## The idea

How many odd numbers are there from 1 to 7? They are 1, 3, 5, 7, so four. The formula is `(7 + 1) // 2 = 4`.

So:

1. Odds from 1 to `high` = `(high + 1) // 2`
2. Odds **below** `low` = `low // 2`
3. Subtract. What is left is the odds between them.

This way we never need a loop, even if `high` is one billion.

## See it step by step

![Step-by-step picture: Count Odd Numbers in an Interval Range](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Odd numbers from 1 to 7: there are 4.
2. Odd numbers smaller than 3: there is 1. We do not want it.
3. 4 − 1 = 3

Answer: 3

</details>

## The code

```python
class Solution:
    def countOdds(self, low, high):
        up_to_high = (high + 1) // 2
        below_low = low // 2
        return up_to_high - below_low
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(1)** — just maths, no loop.
- Memory: **O(1)** — two numbers.

## Common mistake

Looping from `low` to `high`. It is correct but too slow when the range is huge.

---

[← Count the Digits That Divide a Number](../../01-first-steps/009-count-the-digits-that-divide-a-number/) · [All 150 questions](../../README.md) · [Number of Common Factors →](../../01-first-steps/011-number-of-common-factors/)
