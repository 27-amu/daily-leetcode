# 99. Sort Array By Parity

LeetCode 905 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/sort-array-by-parity)

## The question

Return the list with all **even** numbers first and then all **odd** numbers. The order inside each group does not matter.

```text
Input:  nums = [3, 1, 2, 4]
Answer: [2, 4, 3, 1]
```

## The idea

The same pattern as *Move Zeroes*. `place` is the next free spot for an even number.

When `i` finds an even number, swap it to `place` and move `place` one step.

## See it step by step

![Step-by-step picture: Sort Array By Parity](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 3 is odd. Leave it.
2. 1 is odd. Leave it.
3. 2 is even. Swap it to place 0.
4. 4 is even. Swap it to place 1.

Answer: \[2, 4, 3, 1\]

</details>

## The code

```python
class Solution:
    def sortArrayByParity(self, nums):
        place = 0
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                nums[place], nums[i] = nums[i], nums[place]
                place += 1
        return nums
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(1)** — only swaps.

## Common mistake

Sorting by size. The question is only about even and odd.

---

[← Squares of a Sorted Array](../../06-two-pointers/098-squares-of-a-sorted-array/) · [All 150 questions](../../README.md) · [Is Subsequence →](../../06-two-pointers/100-is-subsequence/)
