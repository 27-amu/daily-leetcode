# 22. Build Array from Permutation

LeetCode 1920 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/build-array-from-permutation)

## The question

You get a list `nums` that holds the numbers 0 to n−1 in some order. Build a new list where `answer[i] = nums[nums[i]]`.

```text
Input:  nums = [0, 2, 1, 4, 3]
Answer: [0, 1, 2, 3, 4]
```

## The idea

`nums[nums[i]]` looks scary, but read it from the **inside out**:

1. Look at `nums[i]`. It gives you a number. Call it `j`.
2. Now go to position `j` and take `nums[j]`.

It is like a treasure hunt: the first box tells you which box to open next.

## See it step by step

![Step-by-step picture: Build Array from Permutation](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Box 0 says 0. Go to box 0 and take 0.
2. Box 1 says 2. Go to box 2 and take 1.
3. Box 2 says 1. Go to box 1 and take 2.
4. Box 3 says 4. Go to box 4 and take 3.
5. Box 4 says 3. Go to box 3 and take 4.

Answer: \[0, 1, 2, 3, 4\]

</details>

## The code

```python
class Solution:
    def buildArray(self, nums):
        answer = []
        for i in range(len(nums)):
            j = nums[i]
            answer.append(nums[j])
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each position.
- Memory: **O(n)** — the new list.

## Common mistake

Changing `nums` while you are still reading from it. Use a separate answer list.

---

[← Concatenation of Array](../../02-lists/021-concatenation-of-array/) · [All 150 questions](../../README.md) · [Running Sum of 1d Array →](../../02-lists/023-running-sum-of-1d-array/)
