# 40. Maximum Sum With Exactly K Elements

LeetCode 2656 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/maximum-sum-with-exactly-k-elements)

## The question

Do this exactly `k` times: pick a number from the list, add it to your score, then put it back **one bigger**. Return the highest score you can get.

```text
Input:  nums = [1, 2, 5, 3], k = 3
Answer: 18
```

## The idea

Always pick the biggest number. After you put it back it is even bigger, so it is the best choice again.

If the biggest is 5 and `k = 3`, your score is 5 + 6 + 7. The other numbers never matter.

## See it step by step

![Step-by-step picture: Maximum Sum With Exactly K Elements](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Pick 5. The score is 5. Put back 6.
2. Pick 6. The score is 11. Put back 7.
3. Pick 7. The score is 18. Put back 8.

Answer: 18

</details>

## The code

```python
class Solution:
    def maximizeSum(self, nums, k):
        biggest = max(nums)
        score = 0
        for turn in range(k):
            score += biggest
            biggest += 1
        return score
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n + k)** — find the biggest once, then k small steps.
- Memory: **O(1)** — two variables.

## Common mistake

Searching for the biggest number again in every turn. It is always the same one.

---

[← Find Greatest Common Divisor of Array](../../02-lists/039-find-greatest-common-divisor-of-array/) · [All 150 questions](../../README.md) · [Find Pivot Index →](../../02-lists/041-find-pivot-index/)
