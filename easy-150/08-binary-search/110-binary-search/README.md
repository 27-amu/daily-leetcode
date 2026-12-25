# 110. Binary Search

LeetCode 704 · Easy · Binary Search · [Solve it on LeetCode](https://leetcode.com/problems/binary-search)

## The question

The list is **sorted**. Find `target` and return its index. Return `-1` if it is not there. It must be fast: O(log n).

```text
Input:  nums = [1, 3, 5, 7, 9, 11, 13], target = 9
Answer: 4
```

## The idea

Think of finding a word in a paper dictionary. You open it in the middle. Is your word before or after? You throw away the wrong half and repeat.

- `mid` is the middle of what is left.
- Found it? Return `mid`.
- Middle too small? Search only the right half: `left = mid + 1`.
- Middle too big? Search only the left half: `right = mid - 1`.

## See it step by step

![Step-by-step picture: Binary Search](steps.svg)

<details>
<summary>The same steps as text</summary>

1. The middle is 7. Too small, so 9 must be on the right.
2. The middle is 11. Too big, so 9 must be on the left.
3. The middle is 9. Found it!

Answer: 4

</details>

## The code

```python
class Solution:
    def search(self, nums, target):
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
        return -1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(log n)** — half of the list is thrown away in each step. One million numbers need only about 20 steps.
- Memory: **O(1)** — three indexes.

## Common mistake

Writing `while left < right`. Then the last remaining number is never checked. Use `<=`.

---

[← Lemonade Change](../../07-window-sorting-greedy/109-lemonade-change/) · [All 150 questions](../../README.md) · [Search Insert Position →](../../08-binary-search/111-search-insert-position/)
