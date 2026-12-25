# 41. Find Pivot Index

LeetCode 724 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/find-pivot-index)

## The question

Find a place where the sum of all numbers on its **left** equals the sum of all numbers on its **right**. Return the first such index, or `-1`. (No numbers on a side means the sum is 0.)

```text
Input:  nums = [1, 7, 3, 6, 5, 6]
Answer: 3
```

## The idea

Adding up both sides again and again is slow. Use this instead:

1. Find the total of the whole list once.
2. Walk from left to right and keep the sum of the left side.
3. The right side is what remains: `total - left - nums[i]`.

## See it step by step

![Step-by-step picture: Find Pivot Index](steps.svg)

<details>
<summary>The same steps as text</summary>

1. At 1: left is 0, right is 27. Not equal.
2. At 7: left is 1, right is 20. Not equal.
3. At 3: left is 8, right is 17. Not equal.
4. At 6: left is 11, right is 11. They match!

Answer: 3

</details>

## The code

```python
class Solution:
    def pivotIndex(self, nums):
        total = sum(nums)
        left = 0
        for i in range(len(nums)):
            right = total - left - nums[i]
            if left == right:
                return i
            left += nums[i]
        return -1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk for the total, one walk to search.
- Memory: **O(1)** — three variables.

## Common mistake

Adding `nums[i]` to `left` **before** the check. The number itself is not on either side.

---

[← Maximum Sum With Exactly K Elements](../../02-lists/040-maximum-sum-with-exactly-k-elements/) · [All 150 questions](../../README.md) · [Largest Number At Least Twice of Others →](../../02-lists/042-largest-number-at-least-twice-of-others/)
