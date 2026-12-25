# 20. Calculate Money in Leetcode Bank

LeetCode 1716 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/calculate-money-in-leetcode-bank)

## The question

You save money every day for `n` days, starting on a Monday. On the first Monday you save 1. Each day you save 1 more than the day before. But every new Monday you start again with 1 more than the **last Monday**. Return the total.

```text
Input:  n = 9
Answer: 33
```

## The idea

Number the days 0, 1, 2, ... Then:

- `day // 7` = how many full weeks have passed
- `day % 7` = which day of the week it is (0 = Monday)

So the money on any day is `1 + weeks + weekday`.

## See it step by step

![Step-by-step picture: Calculate Money in Leetcode Bank](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Mon, week 1: save 1. Total is 1.
2. Tue, week 1: save 2. Total is 3.
3. Wed, week 1: save 3. Total is 6.
4. Thu, week 1: save 4. Total is 10.
5. Fri, week 1: save 5. Total is 15.
6. Sat, week 1: save 6. Total is 21.
7. Sun, week 1: save 7. Total is 28.
8. Mon, week 2: save 2. Total is 30.
9. Tue, week 2: save 3. Total is 33.

Answer: 33

</details>

## The code

```python
class Solution:
    def totalMoney(self, n):
        total = 0
        for day in range(n):
            weeks = day // 7
            weekday = day % 7
            money = 1 + weeks + weekday
            total += money
        return total
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each day.
- Memory: **O(1)** — a few numbers.

## Common mistake

Starting every Monday from 1. The second Monday is 2, the third is 3, and so on.

---

[← Water Bottles](../../01-first-steps/019-water-bottles/) · [All 150 questions](../../README.md) · [Concatenation of Array →](../../02-lists/021-concatenation-of-array/)
