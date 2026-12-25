# 38. Maximum Product of Two Elements in an Array

LeetCode 1464 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/maximum-product-of-two-elements-in-an-array)

## The question

Pick two different places in the list. Return the biggest value of `(first − 1) × (second − 1)`.

```text
Input:  nums = [3, 5, 4, 2]
Answer: 12
```

## The idea

To get the biggest product, use the **two biggest numbers**. You can find both in one walk:

- New number beats `first`? The old `first` moves down to `second`, and the new number becomes `first`.
- It only beats `second`? Replace `second`.

It is like a race with a gold and a silver medal.

## See it step by step

![Step-by-step picture: Maximum Product of Two Elements in an Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 3 is the new biggest. The old biggest moves to second place.
2. 5 is the new biggest. The old biggest moves to second place.
3. 4 takes second place.
4. 2 is too small. Nothing changes.
5. (5 − 1) × (4 − 1) = 12

Answer: 12

</details>

## The code

```python
class Solution:
    def maxProduct(self, nums):
        first = 0
        second = 0
        for i in range(len(nums)):
            x = nums[i]
            if x > first:
                second = first
                first = x
            elif x > second:
                second = x
        return (first - 1) * (second - 1)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk. (Sorting also works, but it is slower: O(n log n).)
- Memory: **O(1)** — two variables.

## Common mistake

Forgetting to move the old `first` down to `second` when you find a new biggest number.

---

[← Three Consecutive Odds](../../02-lists/037-three-consecutive-odds/) · [All 150 questions](../../README.md) · [Find Greatest Common Divisor of Array →](../../02-lists/039-find-greatest-common-divisor-of-array/)
