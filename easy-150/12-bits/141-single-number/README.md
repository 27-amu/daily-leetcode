# 141. Single Number

LeetCode 136 · Easy · Bits · [Solve it on LeetCode](https://leetcode.com/problems/single-number)

## The question

Every number appears **twice**, only one number appears once. Return that number. Use no extra memory.

```text
Input:  nums = [4, 1, 2, 1, 2]
Answer: 4
```

## The idea

XOR (written `^` in Python) compares two numbers bit by bit: same bits give 0, different bits give 1. Two facts make it magic:

- `x ^ x = 0` → a number together with itself disappears
- `x ^ 0 = x` → zero changes nothing

So XOR all numbers together. All pairs disappear and only the single number is left. The order does not matter.

## See it step by step

![Step-by-step picture: Single Number](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 0 \^ 4 = 4
2. 4 \^ 1 = 5
3. 5 \^ 2 = 7
4. 7 \^ 1 = 6
5. 6 \^ 2 = 4

Answer: 4

</details>

## The code

```python
class Solution:
    def singleNumber(self, nums):
        result = 0
        for i in range(len(nums)):
            result = result ^ nums[i]
        return result
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(1)** — one number.

## Common mistake

Reading `^` as "to the power of". In Python, power is `**`.

---

[← Range Sum of BST](../../11-trees/140-range-sum-of-bst/) · [All 150 questions](../../README.md) · [Number of 1 Bits →](../../12-bits/142-number-of-1-bits/)
