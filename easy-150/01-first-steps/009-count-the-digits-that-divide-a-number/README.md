# 9. Count the Digits That Divide a Number

LeetCode 2520 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/count-the-digits-that-divide-a-number)

## The question

You get a number `num`. Count how many of its digits divide `num` with no remainder. If a digit appears twice, count it twice. (No digit is 0.)

```text
Input:  num = 1248
Answer: 4
```

## The idea

Take the digits one by one with `% 10` and `// 10`. For each digit ask: "Is `num % digit` equal to 0?" If yes, add 1.

We change a **copy** called `rest`, because we still need the original `num` for the test.

## See it step by step

![Step-by-step picture: Count the Digits That Divide a Number](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Digit 8: 1248 % 8 = 0. It divides, so count it.
2. Digit 4: 1248 % 4 = 0. It divides, so count it.
3. Digit 2: 1248 % 2 = 0. It divides, so count it.
4. Digit 1: 1248 % 1 = 0. It divides, so count it.

Answer: 4

</details>

## The code

```python
class Solution:
    def countDigits(self, num):
        count = 0
        rest = num
        while rest > 0:
            digit = rest % 10
            if num % digit == 0:
                count += 1
            rest //= 10
        return count
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(d)** — d is the number of digits.
- Memory: **O(1)** — a few small variables.

## Common mistake

Changing `num` itself inside the loop. Then the test `num % digit` uses the wrong number.

---

[← Number of Steps to Reduce a Number to Zero](../../01-first-steps/008-number-of-steps-to-reduce-a-number-to-zero/) · [All 150 questions](../../README.md) · [Count Odd Numbers in an Interval Range →](../../01-first-steps/010-count-odd-numbers-in-an-interval-range/)
