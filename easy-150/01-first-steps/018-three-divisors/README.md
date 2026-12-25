# 18. Three Divisors

LeetCode 1952 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/three-divisors)

## The question

Return `True` if `n` has **exactly three** numbers that divide it. For example 4 has 1, 2 and 4.

```text
Input:  n = 9
Answer: True
```

## The idea

Try every number from 1 to `n`. Count the ones that divide `n`. At the end check if the count is 3.

**Fun fact:** only squares of prime numbers have exactly three divisors: 4, 9, 25, 49...

## See it step by step

![Step-by-step picture: Three Divisors](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 1 divides 9. That is divisor number 1.
2. 3 divides 9. That is divisor number 2.
3. 9 divides 9. That is divisor number 3.
4. We found 3 divisors, so the answer is True.

Answer: True

</details>

## The code

```python
class Solution:
    def isThree(self, n):
        count = 0
        for d in range(1, n + 1):
            if n % d == 0:
                count += 1
        return count == 3
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — we try n numbers.
- Memory: **O(1)** — one counter.

## Common mistake

Forgetting that 1 and `n` itself are divisors too.

---

[← Pass the Pillow](../../01-first-steps/017-pass-the-pillow/) · [All 150 questions](../../README.md) · [Water Bottles →](../../01-first-steps/019-water-bottles/)
