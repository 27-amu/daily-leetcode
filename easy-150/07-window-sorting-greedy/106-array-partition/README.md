# 106. Array Partition

LeetCode 561 · Easy · Sliding Window, Sorting and Greedy · [Solve it on LeetCode](https://leetcode.com/problems/array-partition)

## The question

Put the numbers into pairs. From each pair, take the **smaller** number. Add these up. Return the biggest sum you can get.

```text
Input:  nums = [6, 2, 6, 5, 1, 2]
Answer: 9
```

## The idea

In each pair, the bigger number is wasted. To waste as little as possible, pair numbers that are **close** to each other.

Sort the list and pair neighbours. The smaller one of each pair is then at places 0, 2, 4, ...

## See it step by step

![Step-by-step picture: Array Partition](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Sort the numbers. Neighbours become pairs.
2. Pair (1, 2): take 1. Total: 1
3. Pair (2, 5): take 2. Total: 3
4. Pair (6, 6): take 6. Total: 9

Answer: 9

</details>

## The code

```python
class Solution:
    def arrayPairSum(self, nums):
        nums.sort()
        total = 0
        for i in range(0, len(nums), 2):
            total += nums[i]
        return total
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n log n)** — sorting takes the most time.
- Memory: **O(1)** — we sort the same list. (Python uses a little extra memory inside `sort`.)

## Common mistake

Pairing the smallest with the biggest. Then you waste the biggest numbers completely.

---

[← Height Checker](../../07-window-sorting-greedy/105-height-checker/) · [All 150 questions](../../README.md) · [Can Make Arithmetic Progression From Sequence →](../../07-window-sorting-greedy/107-can-make-arithmetic-progression-from-sequence/)
