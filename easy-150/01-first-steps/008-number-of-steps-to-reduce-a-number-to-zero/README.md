# 8. Number of Steps to Reduce a Number to Zero

LeetCode 1342 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/number-of-steps-to-reduce-a-number-to-zero)

## The question

You get a number. If it is even, divide it by 2. If it is odd, subtract 1. Count how many steps it takes to reach 0.

```text
Input:  num = 14
Answer: 6
```

## The idea

There is no trick here. Do exactly what the question says, and add 1 to a counter each time. This is called **simulation**.

## See it step by step

![Step-by-step picture: Number of Steps to Reduce a Number to Zero](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 14 is even, so divide by 2. Now we have 7.
2. 7 is odd, so subtract 1. Now we have 6.
3. 6 is even, so divide by 2. Now we have 3.
4. 3 is odd, so subtract 1. Now we have 2.
5. 2 is even, so divide by 2. Now we have 1.
6. 1 is odd, so subtract 1. Now we have 0.

Answer: 6

</details>

## The code

```python
class Solution:
    def numberOfSteps(self, num):
        steps = 0
        while num > 0:
            old = num
            if num % 2 == 0:
                num //= 2
            else:
                num -= 1
            steps += 1
        return steps
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(log n)** — dividing by 2 makes the number small very quickly.
- Memory: **O(1)** — only a counter.

## Common mistake

Using `/` instead of `//`. In Python `7 / 2` is `3.5`, but `7 // 2` is `3`.

---

[← Subtract the Product and Sum of Digits of an Integer](../../01-first-steps/007-subtract-the-product-and-sum-of-digits-of-an-integer/) · [All 150 questions](../../README.md) · [Count the Digits That Divide a Number →](../../01-first-steps/009-count-the-digits-that-divide-a-number/)
