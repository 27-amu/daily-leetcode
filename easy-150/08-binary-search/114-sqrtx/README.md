# 114. Sqrt(x)

LeetCode 69 · Easy · Binary Search · [Solve it on LeetCode](https://leetcode.com/problems/sqrtx)

## The question

Return the square root of `x`, rounded **down** to a whole number. Do not use a built-in power or root function. Example: √8 = 2.82..., so return 2.

```text
Input:  x = 8
Answer: 2
```

## The idea

We look for the biggest number `m` with `m * m <= x`. Try numbers with binary search:

- `mid * mid <= x` → `mid` is possible. Save it and try a bigger one.
- `mid * mid > x` → too big. Try a smaller one.

The last saved number is the answer.

## See it step by step

![Step-by-step picture: Sqrt(x)](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 4 × 4 = 16. Bigger than 8. Try smaller.
2. 1 × 1 = 1. It fits. Save 1 and try bigger.
3. 2 × 2 = 4. It fits. Save 2 and try bigger.
4. 3 × 3 = 9. Bigger than 8. Try smaller.

Answer: 2

</details>

## The code

```python
class Solution:
    def mySqrt(self, x):
        left = 0
        right = x
        answer = 0
        while left <= right:
            mid = (left + right) // 2
            if mid * mid <= x:
                answer = mid
                left = mid + 1
            else:
                right = mid - 1
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(log x)** — half of the numbers go away in each step.
- Memory: **O(1)** — a few variables.

## Common mistake

Returning a decimal number. The answer must be a whole number, rounded down.

---

[← Guess Number Higher or Lower](../../08-binary-search/113-guess-number-higher-or-lower/) · [All 150 questions](../../README.md) · [Valid Parentheses →](../../09-stacks/115-valid-parentheses/)
