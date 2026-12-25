# 31. Find Numbers with Even Number of Digits

LeetCode 1295 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/find-numbers-with-even-number-of-digits)

## The question

Count how many numbers in the list have an **even number of digits**. For example 12 has 2 digits (even), 345 has 3 digits (odd).

```text
Input:  nums = [12, 345, 2, 6, 7896]
Answer: 2
```

## The idea

The easiest way to count digits: turn the number into text with `str(x)` and take its length with `len`.

## See it step by step

![Step-by-step picture: Find Numbers with Even Number of Digits](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 12 has 2 digits. Even, so count it.
2. 345 has 3 digits. Odd, so skip it.
3. 2 has 1 digit. Odd, so skip it.
4. 6 has 1 digit. Odd, so skip it.
5. 7896 has 4 digits. Even, so count it.

Answer: 2

</details>

## The code

```python
class Solution:
    def findNumbers(self, nums):
        count = 0
        for x in nums:
            digits = len(str(x))
            if digits % 2 == 0:
                count += 1
        return count
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each number.
- Memory: **O(1)** — one counter.

## Common mistake

Checking if the **number** is even. The question is about how many digits it has.

---

[← Create Target Array in the Given Order](../../02-lists/030-create-target-array-in-the-given-order/) · [All 150 questions](../../README.md) · [Number of Employees Who Met the Target →](../../02-lists/032-number-of-employees-who-met-the-target/)
