# 28. Number of Good Pairs

LeetCode 1512 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/number-of-good-pairs)

## The question

A *good pair* is two places `i < j` that hold the same number. Count the good pairs.

```text
Input:  nums = [1, 2, 1, 1, 2]
Answer: 4
```

## The idea

Walk through the list and remember how many times you have seen each number.

When you see a 1 and you already saw two 1s before, the new one makes a pair with **each** of them. So add 2 to the answer.

A dictionary is perfect for this: the key is the number, the value is how often you saw it.

## See it step by step

![Step-by-step picture: Number of Good Pairs](steps.svg)

<details>
<summary>The same steps as text</summary>

1. This is a 1. We saw it 0 times before, so add 0 pairs.
2. This is a 2. We saw it 0 times before, so add 0 pairs.
3. This is a 1. We saw it 1 time before, so add 1 pair.
4. This is a 1. We saw it 2 times before, so add 2 pairs.
5. This is a 2. We saw it 1 time before, so add 1 pair.

Answer: 4

</details>

## The code

```python
class Solution:
    def numIdenticalPairs(self, nums):
        seen = {}
        pairs = 0
        for i in range(len(nums)):
            x = nums[i]
            before = seen.get(x, 0)
            pairs += before
            seen[x] = before + 1
        return pairs
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk. Looking in a dictionary is very fast.
- Memory: **O(n)** — the dictionary can hold every different number.

## Common mistake

Adding 1 to `seen` **before** you add to `pairs`. Then the number makes a pair with itself.

---

[← Final Value of Variable After Performing Operations](../../02-lists/027-final-value-of-variable-after-performing-operations/) · [All 150 questions](../../README.md) · [How Many Numbers Are Smaller Than the Current Number →](../../02-lists/029-how-many-numbers-are-smaller-than-the-current-number/)
