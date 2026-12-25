# 45. Transform Array by Parity

LeetCode 3467 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/transform-array-by-parity)

## The question

Replace every even number with 0 and every odd number with 1. Then sort the list. Return it.

```text
Input:  nums = [4, 3, 2, 1]
Answer: [0, 0, 1, 1]
```

## The idea

After replacing, the list has only 0s and 1s. The sorted list is always: first all the 0s, then all the 1s.

So you do not need to sort. Just **count** the even numbers.

## See it step by step

![Step-by-step picture: Transform Array by Parity](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 4 is even. That will be one 0.
2. 3 is odd. That will be one 1.
3. 2 is even. That will be one 0.
4. 1 is odd. That will be one 1.
5. Write 2 zeros, then 2 ones.

Answer: \[0, 0, 1, 1\]

</details>

## The code

```python
class Solution:
    def transformArray(self, nums):
        evens = 0
        for i in range(len(nums)):
            if nums[i] % 2 == 0:
                evens += 1
        odds = len(nums) - evens
        return [0] * evens + [1] * odds
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk to count.
- Memory: **O(n)** — the answer list.

## Common mistake

Sorting **first** and replacing after. `[1, 2]` would become `[1, 0]`, which is not sorted.

---

[← Monotonic Array](../../02-lists/044-monotonic-array/) · [All 150 questions](../../README.md) · [Number of Students Doing Homework at a Given Time →](../../02-lists/046-number-of-students-doing-homework-at-a-given-time/)
