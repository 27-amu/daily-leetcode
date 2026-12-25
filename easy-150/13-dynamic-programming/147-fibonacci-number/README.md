# 147. Fibonacci Number

LeetCode 509 · Easy · Dynamic Programming · [Solve it on LeetCode](https://leetcode.com/problems/fibonacci-number)

## The question

In the Fibonacci row, each number is the sum of the two before it: 0, 1, 1, 2, 3, 5, 8, ... Return number `n` of the row. (Number 0 is 0, number 1 is 1.)

```text
Input:  n = 6
Answer: 8
```

## The idea

Start with the first two numbers and build the row from the bottom up. You do not need to keep the whole row. The **last two** numbers are enough.

This is your first **dynamic programming** problem. The name sounds hard, but it only means: use the answers you already have.

## See it step by step

![Step-by-step picture: Fibonacci Number](steps.svg)

<details>
<summary>The same steps as text</summary>

1. F(2) = 0 + 1 = 1
2. F(3) = 1 + 1 = 2
3. F(4) = 1 + 2 = 3
4. F(5) = 2 + 3 = 5
5. F(6) = 3 + 5 = 8

Answer: 8

</details>

## The code

```python
class Solution:
    def fib(self, n):
        if n < 2:
            return n
        before = 0
        now = 1
        for i in range(2, n + 1):
            before, now = now, before + now
        return now
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one small step for each number.
- Memory: **O(1)** — only two numbers.

## Common mistake

Calling `fib(n-1) + fib(n-2)` again and again. It solves the same small problems millions of times.

---

[← XOR Operation in an Array](../../12-bits/146-xor-operation-in-an-array/) · [All 150 questions](../../README.md) · [Climbing Stairs →](../../13-dynamic-programming/148-climbing-stairs/)
