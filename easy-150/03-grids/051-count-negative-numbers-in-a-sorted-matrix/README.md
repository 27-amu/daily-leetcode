# 51. Count Negative Numbers in a Sorted Matrix

LeetCode 1351 · Easy · Grids · [Solve it on LeetCode](https://leetcode.com/problems/count-negative-numbers-in-a-sorted-matrix)

## The question

In this grid every row and every column goes from big to small. Count the negative numbers.

```text
Input:  grid = [[4, 3, 2, -1], [3, 2, 1, -1], [-1, -1, -2, -3]]
Answer: 6
```

## The idea

Checking every cell works, but the order helps us to be faster. Start at the **bottom-left** corner:

- If the number is **negative**, everything to its right is negative too. Count them all at once and go **up**.
- If it is **not negative**, go **right**.

## See it step by step

![Step-by-step picture: Count Negative Numbers in a Sorted Matrix](steps.svg)

<details>
<summary>The same steps as text</summary>

1. -1 is negative, so the 4 numbers from here to the right are negative. Go up.
2. 3 is not negative. Go right.
3. 2 is not negative. Go right.
4. 1 is not negative. Go right.
5. -1 is negative, so the 1 number from here to the right is negative. Go up.
6. -1 is negative, so the 1 number from here to the right is negative. Go up.

Answer: 6

</details>

## The code

```python
class Solution:
    def countNegatives(self, grid):
        rows = len(grid)
        cols = len(grid[0])
        r = rows - 1
        c = 0
        count = 0
        while r >= 0 and c < cols:
            if grid[r][c] < 0:
                count += cols - c
                r -= 1
            else:
                c += 1
        return count
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(m + n)** — each step goes up or right, never back.
- Memory: **O(1)** — a few numbers.

## Common mistake

Starting in the top-left corner. There both directions get smaller, so you do not know where to go.

---

[← Flipping an Image](../../03-grids/050-flipping-an-image/) · [All 150 questions](../../README.md) · [Toeplitz Matrix →](../../03-grids/052-toeplitz-matrix/)
