# 97. Merge Sorted Array

LeetCode 88 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/merge-sorted-array)

## The question

You have two sorted lists. `nums1` has `m` numbers and then enough empty places (zeros) for the `n` numbers of `nums2`. Merge `nums2` into `nums1` so that the result is sorted.

```text
Input:  nums1 = [1, 4, 7, 0, 0, 0], m = 3, nums2 = [2, 5, 6], n = 3
Answer: [1, 2, 4, 5, 6, 7]
```

## The idea

If you fill from the front, you overwrite numbers you still need. The free places are at the **back**, so fill from the back:

- Compare the last number of each list.
- Put the **bigger** one at the last free place.
- Move that pointer one step to the left.

Stop when `nums2` is empty. What remains in `nums1` is already in place.

## See it step by step

![Step-by-step picture: Merge Sorted Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 7 is bigger than 6. Put 7 at place 5.
2. 6 is at least as big as 4. Put 6 at place 4.
3. 5 is at least as big as 4. Put 5 at place 3.
4. 4 is bigger than 2. Put 4 at place 2.
5. 2 is at least as big as 1. Put 2 at place 1.

Answer: \[1, 2, 4, 5, 6, 7\]

</details>

## The code

```python
class Solution:
    def merge(self, nums1, m, nums2, n):
        i = m - 1
        j = n - 1
        place = m + n - 1
        while j >= 0:
            if i >= 0 and nums1[i] > nums2[j]:
                nums1[place] = nums1[i]
                i -= 1
            else:
                nums1[place] = nums2[j]
                j -= 1
            place -= 1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(m + n)** — each number is placed once.
- Memory: **O(1)** — no extra list.

## Common mistake

Looping `while i >= 0 and j >= 0` and stopping there. Numbers left in `nums2` are then lost.

---

[← Remove Element](../../06-two-pointers/096-remove-element/) · [All 150 questions](../../README.md) · [Squares of a Sorted Array →](../../06-two-pointers/098-squares-of-a-sorted-array/)
