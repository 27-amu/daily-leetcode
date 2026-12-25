# 26. Shuffle the Array

LeetCode 1470 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/shuffle-the-array)

## The question

The list has `2n` numbers: first all x's, then all y's, like `[x1, x2, x3, y1, y2, y3]`. Return them mixed as `[x1, y1, x2, y2, x3, y3]`.

```text
Input:  nums = [2, 5, 1, 3, 4, 7], n = 3
Answer: [2, 3, 5, 4, 1, 7]
```

## The idea

The first y sits exactly `n` places after the first x. The second y sits `n` places after the second x, and so on.

So for each `i` from 0 to n−1, take `nums[i]` and then `nums[i + n]`.

## See it step by step

![Step-by-step picture: Shuffle the Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Take x = 2 from place 0, then y = 3 from place 0 + 3 = 3.
2. Take x = 5 from place 1, then y = 4 from place 1 + 3 = 4.
3. Take x = 1 from place 2, then y = 7 from place 2 + 3 = 5.

Answer: \[2, 3, 5, 4, 1, 7\]

</details>

## The code

```python
class Solution:
    def shuffle(self, nums, n):
        answer = []
        for i in range(n):
            answer.append(nums[i])
            answer.append(nums[i + n])
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each number is copied once.
- Memory: **O(n)** — the new list.

## Common mistake

Looping over the full length. `i` should stop at `n`, or `i + n` goes past the end of the list.

---

[← Kids With the Greatest Number of Candies](../../02-lists/025-kids-with-the-greatest-number-of-candies/) · [All 150 questions](../../README.md) · [Final Value of Variable After Performing Operations →](../../02-lists/027-final-value-of-variable-after-performing-operations/)
