# 5. Calculate Delayed Arrival Time

LeetCode 2651 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/calculate-delayed-arrival-time)

## The question

A train should arrive at hour `arrivalTime` (24-hour clock). It is late by `delayedTime` hours. Return the hour when it really arrives. Hour 24 is written as 0.

```text
Input:  arrivalTime = 21, delayedTime = 5
Answer: 2
```

## The idea

Add the delay. If the result goes past 23, the clock starts again from 0.

`% 24` does this for us. It keeps the remainder after removing full days: `26 % 24 = 2`, and `24 % 24 = 0`.

## See it step by step

![Step-by-step picture: Calculate Delayed Arrival Time](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Add the delay: 21 + 5 = 26. There is no hour 26 on a clock.
2. Take away one full day (24 hours). We land on hour 2.

Answer: 2

</details>

## The code

```python
class Solution:
    def findDelayedArrivalTime(self, arrivalTime, delayedTime):
        hour = arrivalTime + delayedTime
        return hour % 24
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(1)** — one addition and one remainder.
- Memory: **O(1)** — nothing extra is stored.

## Common mistake

Forgetting midnight. `13 + 11 = 24` must give `0`, not `24`. The `%` handles this.

---

[← Find the Maximum Achievable Number](../../01-first-steps/004-find-the-maximum-achievable-number/) · [All 150 questions](../../README.md) · [Fizz Buzz →](../../01-first-steps/006-fizz-buzz/)
