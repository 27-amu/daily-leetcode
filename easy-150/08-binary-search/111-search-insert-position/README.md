# 111. Search Insert Position

LeetCode 35 · Easy · Binary Search · [Solve it on LeetCode](https://leetcode.com/problems/search-insert-position)

## The question

The list is sorted. If `target` is in it, return its index. If not, return the index where it **should** be put to keep the list sorted.

```text
Input:  nums = [1, 3, 5, 6], target = 4
Answer: 2
```

## The idea

This is normal binary search with one extra gift: when the loop ends without finding the target, `left` stands exactly at the place where it belongs.

Why? Everything left of `left` is smaller than the target, and everything from `left` on is bigger.

## See it step by step

![Step-by-step picture: Search Insert Position](steps.svg)

<details>
<summary>The same steps as text</summary>

1. The middle is 3. It is smaller than 4. Go right.
2. The middle is 5. It is bigger than 4. Go left.
3. Nothing is left to search. 4 belongs at index 2.

Answer: 2

</details>

## The code

```python
class Solution:
    def searchInsert(self, nums, target):
        left = 0
        right = len(nums) - 1
        while left <= right:
            mid = (left + right) // 2
            if nums[mid] == target:
                return mid
            if nums[mid] < target:
                left = mid + 1
            else:
                right = mid - 1
        return left
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(log n)** — half of the list goes away in each step.
- Memory: **O(1)** — three indexes.

## Common mistake

Returning `mid` or `left + 1` at the end. It is just `left`.

---

[← Binary Search](../../08-binary-search/110-binary-search/) · [All 150 questions](../../README.md) · [First Bad Version →](../../08-binary-search/112-first-bad-version/)
