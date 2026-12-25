# 105. Height Checker

LeetCode 1051 · Easy · Sliding Window, Sorting and Greedy · [Solve it on LeetCode](https://leetcode.com/problems/height-checker)

## The question

Students should stand in a line from small to tall. Count how many students stand at the **wrong place**.

```text
Input:  heights = [1, 1, 4, 2, 1]
Answer: 2
```

## The idea

Make a sorted copy: this is how the line should look. Then compare both lines place by place and count the differences.

## See it step by step

![Step-by-step picture: Height Checker](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Place 0: we have 1, it should be 1. Correct.
2. Place 1: we have 1, it should be 1. Correct.
3. Place 2: we have 4, it should be 1. Wrong!
4. Place 3: we have 2, it should be 2. Correct.
5. Place 4: we have 1, it should be 4. Wrong!

Answer: 2

</details>

## The code

```python
class Solution:
    def heightChecker(self, heights):
        expected = sorted(heights)
        wrong = 0
        for i in range(len(heights)):
            if heights[i] != expected[i]:
                wrong += 1
        return wrong
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n log n)** — sorting takes the most time.
- Memory: **O(n)** — the sorted copy.

## Common mistake

Using `heights.sort()`. It changes the original line, so you have nothing to compare with. Use `sorted()`.

---

[← Best Time to Buy and Sell Stock](../../07-window-sorting-greedy/104-best-time-to-buy-and-sell-stock/) · [All 150 questions](../../README.md) · [Array Partition →](../../07-window-sorting-greedy/106-array-partition/)
