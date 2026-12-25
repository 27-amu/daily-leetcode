# 47. Count Pairs Whose Sum is Less than Target

LeetCode 2824 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/count-pairs-whose-sum-is-less-than-target)

## The question

Count the pairs of places `i < j` where `nums[i] + nums[j]` is **smaller** than `target`.

```text
Input:  nums = [-1, 1, 2, 3], target = 3
Answer: 3
```

## The idea

The simple way to check all pairs is two loops:

- The first loop picks `i`.
- The second loop picks `j`, always **after** `i`. So no pair is counted twice.

This "check everything" way is called **brute force**. It is fine for small lists.

## See it step by step

![Step-by-step picture: Count Pairs Whose Sum is Less than Target](steps.svg)

<details>
<summary>The same steps as text</summary>

1. -1 + 1 = 0. Smaller than 3, count it.
2. -1 + 2 = 1. Smaller than 3, count it.
3. -1 + 3 = 2. Smaller than 3, count it.
4. 1 + 2 = 3. Not smaller than 3.
5. 1 + 3 = 4. Not smaller than 3.
6. 2 + 3 = 5. Not smaller than 3.

Answer: 3

</details>

## The code

```python
class Solution:
    def countPairs(self, nums, target):
        count = 0
        for i in range(len(nums)):
            for j in range(i + 1, len(nums)):
                if nums[i] + nums[j] < target:
                    count += 1
        return count
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n²)** — two loops, one inside the other.
- Memory: **O(1)** — one counter.

## Common mistake

Starting `j` at 0. Then you count every pair twice and also pair a number with itself.

---

[← Number of Students Doing Homework at a Given Time](../../02-lists/046-number-of-students-doing-homework-at-a-given-time/) · [All 150 questions](../../README.md) · [Matrix Diagonal Sum →](../../03-grids/048-matrix-diagonal-sum/)
