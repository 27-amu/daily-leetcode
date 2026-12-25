# 86. Missing Number

LeetCode 268 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/missing-number)

## The question

The list has `n` different numbers from 0 to `n`. So exactly **one** number is missing. Return it.

```text
Input:  nums = [3, 0, 1, 4]
Answer: 2
```

## The idea

You know what the sum **should** be if nothing was missing: `0 + 1 + 2 + ... + n = n * (n + 1) / 2`.

Subtract the real sum. The difference is the missing number.

## See it step by step

![Step-by-step picture: Missing Number](steps.svg)

<details>
<summary>The same steps as text</summary>

1. With nothing missing, 0 + 1 + ... + 4 should be 10.
2. The real sum is 8.
3. 10 − 8 = 2. So 2 is missing.

Answer: 2

</details>

## The code

```python
class Solution:
    def missingNumber(self, nums):
        n = len(nums)
        expected = n * (n + 1) // 2
        real = sum(nums)
        return expected - real
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — adding all numbers once.
- Memory: **O(1)** — two numbers.

## Common mistake

Forgetting that the missing number can be 0 or `n` itself. The formula handles both.

---

[← Isomorphic Strings](../../05-dictionaries-and-sets/085-isomorphic-strings/) · [All 150 questions](../../README.md) · [Find All Numbers Disappeared in an Array →](../../05-dictionaries-and-sets/087-find-all-numbers-disappeared-in-an-array/)
