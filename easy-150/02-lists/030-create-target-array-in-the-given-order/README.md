# 30. Create Target Array in the Given Order

LeetCode 1389 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/create-target-array-in-the-given-order)

## The question

You get two lists. Start with an empty `target`. For each `i`, put `nums[i]` into `target` at place `index[i]`. Numbers already there move to the right. Return `target`.

```text
Input:  nums = [0, 1, 2, 3, 4], index = [0, 1, 2, 2, 1]
Answer: [0, 4, 1, 3, 2]
```

## The idea

Think of people joining a queue in the middle. Everyone behind them takes one step back.

Python has a tool that does exactly this: `target.insert(place, value)`.

## See it step by step

![Step-by-step picture: Create Target Array in the Given Order](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Put 0 at place 0.
2. Put 1 at place 1.
3. Put 2 at place 2.
4. Put 3 at place 2. The others move right.
5. Put 4 at place 1. The others move right.

Answer: \[0, 4, 1, 3, 2\]

</details>

## The code

```python
class Solution:
    def createTargetArray(self, nums, index):
        target = []
        for i in range(len(nums)):
            target.insert(index[i], nums[i])
        return target
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n²)** — each insert may have to move many numbers.
- Memory: **O(n)** — the target list.

## Common mistake

Writing `target[place] = value`. That **replaces** a number. `insert` makes room for it.

---

[← How Many Numbers Are Smaller Than the Current Number](../../02-lists/029-how-many-numbers-are-smaller-than-the-current-number/) · [All 150 questions](../../README.md) · [Find Numbers with Even Number of Digits →](../../02-lists/031-find-numbers-with-even-number-of-digits/)
