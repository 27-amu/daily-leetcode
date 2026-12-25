# 35. Find the Highest Altitude

LeetCode 1732 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/find-the-highest-altitude)

## The question

A biker starts at height 0. `gain[i]` says how much they go up (or down) in each part of the trip. Return the **highest** height they reach.

```text
Input:  gain = [-5, 1, 5, 3, -7]
Answer: 4
```

## The idea

This joins two patterns you already know:

- a **running total** (the height now)
- the **best so far** (the highest height)

Start `highest` at 0, because the biker starts at height 0.

## See it step by step

![Step-by-step picture: Find the Highest Altitude](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Down 5. Height is -5. Highest so far is 0.
2. Up 1. Height is -4. Highest so far is 0.
3. Up 5. Height is 1. Highest so far is 1.
4. Up 3. Height is 4. Highest so far is 4.
5. Down 7. Height is -3. Highest so far is 4.

Answer: 4

</details>

## The code

```python
class Solution:
    def largestAltitude(self, gain):
        height = 0
        highest = 0
        for i in range(len(gain)):
            height += gain[i]
            highest = max(highest, height)
        return highest
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each part of the trip.
- Memory: **O(1)** — two variables.

## Common mistake

Starting `highest` with the first gain. If the biker only goes down, the answer is 0 (the start).

---

[← Find Words Containing Character](../../02-lists/034-find-words-containing-character/) · [All 150 questions](../../README.md) · [Max Consecutive Ones →](../../02-lists/036-max-consecutive-ones/)
