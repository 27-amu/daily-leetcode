# 32. Number of Employees Who Met the Target

LeetCode 2798 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/number-of-employees-who-met-the-target)

## The question

Each number is how many hours an employee worked. Count how many employees worked **at least** `target` hours.

```text
Input:  hours = [0, 3, 1, 4, 2], target = 2
Answer: 3
```

## The idea

The most basic counting pattern there is:

1. Start a counter at 0.
2. Look at each item.
3. If it passes the test, add 1.

## See it step by step

![Step-by-step picture: Number of Employees Who Met the Target](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Is 0 at least 2? No.
2. Is 3 at least 2? Yes, count it.
3. Is 1 at least 2? No.
4. Is 4 at least 2? Yes, count it.
5. Is 2 at least 2? Yes, count it.

Answer: 3

</details>

## The code

```python
class Solution:
    def numberOfEmployeesWhoMetTarget(self, hours, target):
        count = 0
        for i in range(len(hours)):
            if hours[i] >= target:
                count += 1
        return count
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each employee.
- Memory: **O(1)** — one counter.

## Common mistake

Using `>` instead of `>=`. "At least 2" includes 2.

---

[← Find Numbers with Even Number of Digits](../../02-lists/031-find-numbers-with-even-number-of-digits/) · [All 150 questions](../../README.md) · [Find Minimum Operations to Make All Elements Divisible by Three →](../../02-lists/033-find-minimum-operations-to-make-all-elements-divisible-by-three/)
