# 23. Running Sum of 1d Array

LeetCode 1480 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/running-sum-of-1d-array)

## The question

Return a list where each place holds the sum of all numbers **up to and including** that place. `[1, 2, 3]` becomes `[1, 3, 6]`.

```text
Input:  nums = [3, 1, 2, 10]
Answer: [3, 4, 6, 16]
```

## The idea

Think of a money box. Every day you put some coins in and write down how much is inside.

You do not count all the coins again each day. You just add today's coins to yesterday's total.

## See it step by step

![Step-by-step picture: Running Sum of 1d Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Add 3. The total is now 3. Write it down.
2. Add 1. The total is now 4. Write it down.
3. Add 2. The total is now 6. Write it down.
4. Add 10. The total is now 16. Write it down.

Answer: \[3, 4, 6, 16\]

</details>

## The code

```python
class Solution:
    def runningSum(self, nums):
        total = 0
        answer = []
        for i in range(len(nums)):
            total += nums[i]
            answer.append(total)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each number is added once.
- Memory: **O(n)** — the answer list.

## Common mistake

Adding from the start again for every position. It works, but it is slow: O(n²).

---

[← Build Array from Permutation](../../02-lists/022-build-array-from-permutation/) · [All 150 questions](../../README.md) · [Richest Customer Wealth →](../../02-lists/024-richest-customer-wealth/)
