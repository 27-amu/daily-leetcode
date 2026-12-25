# 52. Toeplitz Matrix

LeetCode 766 · Easy · Grids · [Solve it on LeetCode](https://leetcode.com/problems/toeplitz-matrix)

## The question

Return `True` if every diagonal that goes from top-left to bottom-right has the **same number** all the way.

```text
Input:  matrix = [[1, 2, 3], [5, 1, 2], [9, 5, 1]]
Answer: True
```

## The idea

You do not have to follow whole diagonals. Just check each cell against the cell **one up and one left** of it. If every such pair is equal, every diagonal is equal too.

The first row and the first column have no upper-left neighbour, so start at row 1, column 1.

## See it step by step

![Step-by-step picture: Toeplitz Matrix](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Compare 1 with its upper-left neighbour 1. Same.
2. Compare 2 with its upper-left neighbour 2. Same.
3. Compare 5 with its upper-left neighbour 5. Same.
4. Compare 1 with its upper-left neighbour 1. Same.

Answer: True

</details>

## The code

```python
class Solution:
    def isToeplitzMatrix(self, matrix):
        for r in range(1, len(matrix)):
            for c in range(1, len(matrix[0])):
                if matrix[r][c] != matrix[r - 1][c - 1]:
                    return False
        return True
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(m × n)** — one check for each cell.
- Memory: **O(1)** — nothing extra is stored.

## Common mistake

Starting the loops at 0. In Python `matrix[-1]` means the **last** row, so you get a wrong answer and no error.

---

[← Count Negative Numbers in a Sorted Matrix](../../03-grids/051-count-negative-numbers-in-a-sorted-matrix/) · [All 150 questions](../../README.md) · [Island Perimeter →](../../03-grids/053-island-perimeter/)
