# 36. Max Consecutive Ones

LeetCode 485 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/max-consecutive-ones)

## The question

The list has only 0 and 1. Return the length of the **longest row of 1s**.

```text
Input:  nums = [1, 1, 0, 1, 1, 1]
Answer: 3
```

## The idea

Walk from left to right with a counter:

- See a 1 → counter goes up by 1.
- See a 0 → the row is broken. Counter goes back to 0.

Always remember the best counter value you have seen.

## See it step by step

![Step-by-step picture: Max Consecutive Ones](steps.svg)

<details>
<summary>The same steps as text</summary>

1. A 1! The row is now 1 long.
2. A 1! The row is now 2 long.
3. A 0. The row is broken, start again from 0.
4. A 1! The row is now 1 long.
5. A 1! The row is now 2 long.
6. A 1! The row is now 3 long.

Answer: 3

</details>

## The code

```python
class Solution:
    def findMaxConsecutiveOnes(self, nums):
        streak = 0
        best = 0
        for i in range(len(nums)):
            if nums[i] == 1:
                streak += 1
            else:
                streak = 0
            best = max(best, streak)
        return best
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(1)** — two counters.

## Common mistake

Updating `best` only when you see a 0. Then you miss a row that goes to the very end of the list.

---

[← Find the Highest Altitude](../../02-lists/035-find-the-highest-altitude/) · [All 150 questions](../../README.md) · [Three Consecutive Odds →](../../02-lists/037-three-consecutive-odds/)
