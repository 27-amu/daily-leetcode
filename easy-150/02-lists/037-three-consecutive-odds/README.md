# 37. Three Consecutive Odds

LeetCode 1550 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/three-consecutive-odds)

## The question

Return `True` if there are **three odd numbers next to each other** in the list.

```text
Input:  arr = [2, 6, 1, 3, 5]
Answer: True
```

## The idea

This is the same pattern as *Max Consecutive Ones*. Count odd numbers in a row. An even number sets the counter back to 0. If the counter reaches 3, stop and return `True`.

## See it step by step

![Step-by-step picture: Three Consecutive Odds](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 2 is even. Back to 0.
2. 6 is even. Back to 0.
3. 1 is odd. Odd numbers in a row: 1
4. 3 is odd. Odd numbers in a row: 2
5. 5 is odd. Odd numbers in a row: 3

Answer: True

</details>

## The code

```python
class Solution:
    def threeConsecutiveOdds(self, arr):
        streak = 0
        for i in range(len(arr)):
            if arr[i] % 2 == 1:
                streak += 1
            else:
                streak = 0
            if streak == 3:
                return True
        return False
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(1)** — one counter.

## Common mistake

Forgetting to reset the counter. Then you count all odd numbers, not odd numbers in a row.

---

[← Max Consecutive Ones](../../02-lists/036-max-consecutive-ones/) · [All 150 questions](../../README.md) · [Maximum Product of Two Elements in an Array →](../../02-lists/038-maximum-product-of-two-elements-in-an-array/)
