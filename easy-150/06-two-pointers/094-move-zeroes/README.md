# 94. Move Zeroes

LeetCode 283 · Easy · Two Pointers · [Solve it on LeetCode](https://leetcode.com/problems/move-zeroes)

## The question

Move all zeros to the end of the list. The other numbers must keep their order. Change the list in place.

```text
Input:  nums = [0, 1, 0, 3, 12]
Answer: [1, 3, 12, 0, 0]
```

## The idea

Use two pointers:

- `i` looks at every number.
- `place` is the spot where the next non-zero number should go.

When `i` finds a non-zero number, swap it into `place` and move `place` one step. The zeros move to the back by themselves.

## See it step by step

![Step-by-step picture: Move Zeroes](steps.svg)

<details>
<summary>The same steps as text</summary>

1. A zero. Leave it and go on.
2. Found 1. Swap it to place 0.
3. A zero. Leave it and go on.
4. Found 3. Swap it to place 1.
5. Found 12. Swap it to place 2.

Answer: \[1, 3, 12, 0, 0\]

</details>

## The code

```python
class Solution:
    def moveZeroes(self, nums):
        place = 0
        for i in range(len(nums)):
            if nums[i] != 0:
                nums[place], nums[i] = nums[i], nums[place]
                place += 1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(1)** — we only swap inside the list.

## Common mistake

Removing items from the list while you loop over it. Some numbers get skipped.

---

[← Valid Palindrome](../../06-two-pointers/093-valid-palindrome/) · [All 150 questions](../../README.md) · [Remove Duplicates from Sorted Array →](../../06-two-pointers/095-remove-duplicates-from-sorted-array/)
