# 33. Find Minimum Operations to Make All Elements Divisible by Three

LeetCode 3190 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/find-minimum-operations-to-make-all-elements-divisible-by-three)

## The question

In one step you can add 1 to a number or take away 1. Return the fewest steps to make **every** number divisible by 3.

```text
Input:  nums = [1, 6, 5, 4]
Answer: 3
```

## The idea

Divide a number by 3 and look at the remainder. There are only three cases:

- Remainder 0: already fine. 0 steps.
- Remainder 1 (like 4): take away 1. 1 step.
- Remainder 2 (like 5): add 1. 1 step.

So the answer is just "how many numbers are **not** divisible by 3?"

## See it step by step

![Step-by-step picture: Find Minimum Operations to Make All Elements Divisible by Three](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 1 % 3 = 1. Take away 1 → 0
2. 6 % 3 = 0. Already fine.
3. 5 % 3 = 2. Add 1 → 6
4. 4 % 3 = 1. Take away 1 → 3

Answer: 3

</details>

## The code

```python
class Solution:
    def minimumOperations(self, nums):
        steps = 0
        for i in range(len(nums)):
            if nums[i] % 3 != 0:
                steps += 1
        return steps
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one check for each number.
- Memory: **O(1)** — one counter.

## Common mistake

Adding the remainder itself. For 5 the remainder is 2, but you only need 1 step (5 → 6).

---

[← Number of Employees Who Met the Target](../../02-lists/032-number-of-employees-who-met-the-target/) · [All 150 questions](../../README.md) · [Find Words Containing Character →](../../02-lists/034-find-words-containing-character/)
