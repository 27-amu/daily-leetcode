# 29. How Many Numbers Are Smaller Than the Current Number

LeetCode 1365 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/how-many-numbers-are-smaller-than-the-current-number)

## The question

For each number, count how many numbers in the list are smaller than it. Return all the counts.

```text
Input:  nums = [8, 1, 2, 2, 3]
Answer: [4, 0, 1, 1, 3]
```

## The idea

If you put the numbers in order, the place of a number tells you how many are smaller. In `[1, 2, 2, 3, 8]`, the 3 is at index 3, so three numbers are smaller.

If a number appears more than once, use the **first** place where it appears.

1. Make a sorted copy.
2. Save the first index of each number in a dictionary.
3. Look up every number of the original list.

## See it step by step

![Step-by-step picture: How Many Numbers Are Smaller Than the Current Number](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Make a sorted copy.
2. 1 is first seen at index 0, so 0 numbers are smaller.
3. 2 is first seen at index 1, so 1 number is smaller.
4. 2 is already saved. Keep the first place.
5. 3 is first seen at index 3, so 3 numbers are smaller.
6. 8 is first seen at index 4, so 4 numbers are smaller.
7. Look up each number of the original list.

Answer: \[4, 0, 1, 1, 3\]

</details>

## The code

```python
class Solution:
    def smallerNumbersThanCurrent(self, nums):
        ordered = sorted(nums)
        smaller = {}
        for i in range(len(ordered)):
            if ordered[i] not in smaller:
                smaller[ordered[i]] = i
        return [smaller[x] for x in nums]
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n log n)** — sorting is the slowest part.
- Memory: **O(n)** — the sorted copy and the dictionary.

## Common mistake

Overwriting the saved index when a number repeats. Then equal numbers are counted as smaller.

---

[← Number of Good Pairs](../../02-lists/028-number-of-good-pairs/) · [All 150 questions](../../README.md) · [Create Target Array in the Given Order →](../../02-lists/030-create-target-array-in-the-given-order/)
