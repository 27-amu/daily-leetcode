# 44. Monotonic Array

LeetCode 896 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/monotonic-array)

## The question

A list is *monotonic* if it only goes up (or stays equal), or only goes down (or stays equal). Return `True` if the list is monotonic.

```text
Input:  nums = [1, 3, 3, 2]
Answer: False
```

## The idea

Start by believing both things: "it goes up" and "it goes down". Then compare neighbours:

- If the next number is **smaller**, it cannot be "going up".
- If the next number is **bigger**, it cannot be "going down".

At the end, at least one of the two must still be true.

## See it step by step

![Step-by-step picture: Monotonic Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 1 → 3: it went up, so "down" is false.
2. 3 → 3: it stayed equal, nothing changes.
3. 3 → 2: it went down, so "up" is false.

Answer: False

</details>

## The code

```python
class Solution:
    def isMonotonic(self, nums):
        up = True
        down = True
        for i in range(1, len(nums)):
            if nums[i] < nums[i - 1]:
                up = False
            if nums[i] > nums[i - 1]:
                down = False
        return up or down
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — we compare each pair of neighbours once.
- Memory: **O(1)** — two yes/no variables.

## Common mistake

Deciding the direction from the first two numbers. They can be equal, like in `[2, 2, 3]`.

---

[← Plus One](../../02-lists/043-plus-one/) · [All 150 questions](../../README.md) · [Transform Array by Parity →](../../02-lists/045-transform-array-by-parity/)
