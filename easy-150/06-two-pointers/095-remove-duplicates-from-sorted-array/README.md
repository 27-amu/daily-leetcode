# 95. Remove Duplicates from Sorted Array

LeetCode 26 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/remove-duplicates-from-sorted-array)

## The question

The list is **sorted**. Move all different numbers to the front, each one only once, in the same order. Return how many different numbers there are. (What stands behind them does not matter.)

```text
Input:  nums = [1, 1, 2, 3, 3]
Answer: 3, and the list starts with [1, 2, 3]
```

## The idea

In a sorted list, equal numbers stand next to each other. So a number is new when it differs from the one **before** it.

- `i` reads every number.
- `place` is the next free spot at the front.

New number? Write it at `place` and move `place` one step.

## See it step by step

![Step-by-step picture: Remove Duplicates from Sorted Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 1 is the same as before. Skip it.
2. 2 is new. Write it at place 1.
3. 3 is new. Write it at place 2.
4. 3 is the same as before. Skip it.

Answer: 3, and the list starts with \[1, 2, 3\]

</details>

## The code

```python
class Solution:
    def removeDuplicates(self, nums):
        place = 1
        for i in range(1, len(nums)):
            if nums[i] != nums[i - 1]:
                nums[place] = nums[i]
                place += 1
        return place
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(1)** — we write into the same list.

## Common mistake

Starting `place` at 0. The first number is always kept, so the first free spot is 1.

---

[← Move Zeroes](../../06-two-pointers/094-move-zeroes/) · [All 150 questions](../../README.md) · [Remove Element →](../../06-two-pointers/096-remove-element/)
