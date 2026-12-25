# 103. Maximum Average Subarray I

LeetCode 643 · Easy · Sliding Window, Sorting and Greedy · [Solve it on LeetCode](https://leetcode.com/problems/maximum-average-subarray-i)

## The question

Look at every group of `k` numbers that stand next to each other. Return the biggest **average** of such a group.

```text
Input:  nums = [1, 12, -5, -6, 50, 3], k = 4
Answer: 12.75
```

## The idea

The group with the biggest **sum** also has the biggest average.

Adding `k` numbers again for every group is slow. Use a **sliding window**: when the window moves one step to the right,

- one new number comes in → add it
- one old number goes out → subtract it

## See it step by step

![Step-by-step picture: Maximum Average Subarray I](steps.svg)

<details>
<summary>The same steps as text</summary>

1. The first window has the sum 2.
2. 50 comes in, 1 goes out. Sum: 51. Best: 51
3. 3 comes in, 12 goes out. Sum: 42. Best: 51

Answer: 12.75

</details>

## The code

```python
class Solution:
    def findMaxAverage(self, nums, k):
        window = sum(nums[:k])
        best = window
        for i in range(k, len(nums)):
            window += nums[i] - nums[i - k]
            best = max(best, window)
        return best / k
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each step is one addition and one subtraction.
- Memory: **O(1)** — two variables.

## Common mistake

Starting `best` at 0. If all numbers are negative, the answer must be negative.

---

[← Find First Palindromic String in the Array](../../06-two-pointers/102-find-first-palindromic-string-in-the-array/) · [All 150 questions](../../README.md) · [Best Time to Buy and Sell Stock →](../../07-window-sorting-greedy/104-best-time-to-buy-and-sell-stock/)
