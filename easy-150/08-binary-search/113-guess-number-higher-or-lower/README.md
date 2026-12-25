# 113. Guess Number Higher or Lower

LeetCode 374 · Easy · Binary Search · [Solve it on LeetCode](https://leetcode.com/problems/guess-number-higher-or-lower)

## The question

I picked a number from 1 to `n`. You guess with `guess(num)`. It returns `-1` if my number is **lower**, `1` if my number is **higher**, and `0` if you are right. Return my number.

```text
Input:  n = 10 (the secret number is 6)
Answer: 6
```

## The idea

You know this game! The best way is to always guess the **middle**. Each answer removes half of the numbers.

## See it step by step

![Step-by-step picture: Guess Number Higher or Lower](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Guess 5. The number is higher.
2. Guess 8. The number is lower.
3. Guess 6. Correct!

Answer: 6

</details>

## The code

```python
class Solution:
    def guessNumber(self, n):
        left = 1
        right = n
        while left <= right:
            mid = (left + right) // 2
            result = guess(mid)
            if result == 0:
                return mid
            if result == 1:
                left = mid + 1
            else:
                right = mid - 1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(log n)** — half of the numbers go away with each guess.
- Memory: **O(1)** — a few variables.

## Common mistake

Mixing up the signs. `-1` means **my number** is lower than your guess, not that your guess is too low.

---

[← First Bad Version](../../08-binary-search/112-first-bad-version/) · [All 150 questions](../../README.md) · [Sqrt(x) →](../../08-binary-search/114-sqrtx/)
