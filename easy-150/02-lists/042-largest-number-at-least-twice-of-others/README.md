# 42. Largest Number At Least Twice of Others

LeetCode 747 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/largest-number-at-least-twice-of-others)

## The question

Is the biggest number at least **two times** every other number? If yes, return its index. If no, return `-1`.

```text
Input:  nums = [3, 6, 1, 0]
Answer: 1
```

## The idea

You do not have to check against every number. If the biggest is at least double the **second biggest**, it is at least double all the others too.

So find first and second place in one walk (like *Maximum Product of Two Elements*), and remember the index of the first.

## See it step by step

![Step-by-step picture: Largest Number At Least Twice of Others](steps.svg)

<details>
<summary>The same steps as text</summary>

1. After 3: biggest is 3.
2. After 6: biggest is 6, second is 3.
3. After 1: biggest is 6, second is 3.
4. After 0: biggest is 6, second is 3.
5. Is 6 at least 2 × 3 = 6? Yes!

Answer: 1

</details>

## The code

```python
class Solution:
    def dominantIndex(self, nums):
        first = -1
        second = -1
        place = -1
        for i in range(len(nums)):
            if nums[i] > first:
                second = first
                first = nums[i]
                place = i
            elif nums[i] > second:
                second = nums[i]
        if first >= 2 * second:
            return place
        return -1
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(1)** — three variables.

## Common mistake

Returning the biggest **number**. The question wants its **index**.

---

[← Find Pivot Index](../../02-lists/041-find-pivot-index/) · [All 150 questions](../../README.md) · [Plus One →](../../02-lists/043-plus-one/)
