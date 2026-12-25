# 98. Squares of a Sorted Array

LeetCode 977 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/squares-of-a-sorted-array)

## The question

The list is sorted and can have negative numbers. Square every number and return the squares in sorted order.

```text
Input:  nums = [-4, -1, 0, 3, 10]
Answer: [0, 1, 9, 16, 100]
```

## The idea

`[-4, -1, 0, 3]` becomes `[16, 1, 0, 9]`, which is not sorted. But look: big squares come from the **two ends**, because −4 is far from zero, and so is 3.

1. Compare both ends.
2. Put the bigger square at the **last** free place of the answer.
3. Move that end inside.

## See it step by step

![Step-by-step picture: Squares of a Sorted Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Compare 16 and 100. The right one is bigger. Write 100.
2. Compare 16 and 9. The left one is bigger. Write 16.
3. Compare 1 and 9. The right one is bigger. Write 9.
4. Compare 1 and 0. The left one is bigger. Write 1.
5. Compare 0 and 0. They are equal. Write 0.

Answer: \[0, 1, 9, 16, 100\]

</details>

## The code

```python
class Solution:
    def sortedSquares(self, nums):
        left = 0
        right = len(nums) - 1
        answer = [0] * len(nums)
        for place in range(len(nums) - 1, -1, -1):
            a = nums[left] ** 2
            b = nums[right] ** 2
            if a > b:
                answer[place] = a
                left += 1
            else:
                answer[place] = b
                right -= 1
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each place.
- Memory: **O(n)** — the answer list.

## Common mistake

Squaring and then sorting. It works, but it is slower: O(n log n). Try the two-pointer way.

---

[← Merge Sorted Array](../../06-two-pointers/097-merge-sorted-array/) · [All 150 questions](../../README.md) · [Sort Array By Parity →](../../06-two-pointers/099-sort-array-by-parity/)
