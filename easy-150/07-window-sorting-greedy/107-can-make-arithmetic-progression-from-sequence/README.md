# 107. Can Make Arithmetic Progression From Sequence

LeetCode 1502 · Easy · Sliding Window, Sorting and Greedy · [Solve it on LeetCode](https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence)

## The question

Can you put the numbers in an order where the step between neighbours is always the same? For example 3, 5, 1 → 1, 3, 5 (step 2).

```text
Input:  arr = [7, 3, 5, 1]
Answer: True
```

## The idea

If it is possible, then the **sorted** order works. So:

1. Sort the list.
2. The first step is `arr[1] - arr[0]`.
3. Check that every other step is the same.

## See it step by step

![Step-by-step picture: Can Make Arithmetic Progression From Sequence](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Sort the list. The first step is 3 − 1 = 2.
2. 5 − 3 = 2. Same step, good.
3. 7 − 5 = 2. Same step, good.

Answer: True

</details>

## The code

```python
class Solution:
    def canMakeArithmeticProgression(self, arr):
        arr.sort()
        step = arr[1] - arr[0]
        for i in range(2, len(arr)):
            if arr[i] - arr[i - 1] != step:
                return False
        return True
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n log n)** — sorting takes the most time.
- Memory: **O(1)** — one variable. (Python uses a little extra memory inside `sort`.)

## Common mistake

Checking the steps without sorting first.

---

[← Array Partition](../../07-window-sorting-greedy/106-array-partition/) · [All 150 questions](../../README.md) · [Assign Cookies →](../../07-window-sorting-greedy/108-assign-cookies/)
