# 96. Remove Element

LeetCode 27 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/remove-element)

## The question

Remove every number equal to `val` from the list, in place. Return how many numbers are left. They must stand at the front of the list.

```text
Input:  nums = [3, 2, 5, 3, 4], val = 3
Answer: 3, and the list starts with [2, 5, 4]
```

## The idea

The same pattern as before. `i` reads every number, `place` is the next free spot.

If the number is **not** `val`, keep it: write it at `place` and move `place` one step. If it is `val`, just skip it.

## See it step by step

![Step-by-step picture: Remove Element](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 3 must go. Skip it.
2. Keep 2. Write it at place 0.
3. Keep 5. Write it at place 1.
4. 3 must go. Skip it.
5. Keep 4. Write it at place 2.

Answer: 3, and the list starts with \[2, 5, 4\]

</details>

## The code

```python
class Solution:
    def removeElement(self, nums, val):
        place = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[place] = nums[i]
                place += 1
        return place
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(1)** — we write into the same list.

## Common mistake

Using `nums.remove(val)` in a loop. Each call moves many numbers, so it is slow: O(n²).

---

[← Remove Duplicates from Sorted Array](../../06-two-pointers/095-remove-duplicates-from-sorted-array/) · [All 150 questions](../../README.md) · [Merge Sorted Array →](../../06-two-pointers/097-merge-sorted-array/)
