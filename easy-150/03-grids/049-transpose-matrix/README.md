# 49. Transpose Matrix

LeetCode 867 · Easy · Grids · [Solve it on LeetCode](https://leetcode.com/problems/transpose-matrix)

## The question

Flip the grid over its diagonal: every **column** becomes a **row**. Return the new grid.

```text
Input:  matrix = [[1, 2, 3], [4, 5, 6]]
Answer: [[1, 4], [2, 5], [3, 6]]
```

## The idea

The number at row `r`, column `c` moves to row `c`, column `r`.

So to build new row number `c`, walk down column `c` of the old grid.

## See it step by step

![Step-by-step picture: Transpose Matrix](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Walk down column 0: 1, 4. This is the new row 0.
2. Walk down column 1: 2, 5. This is the new row 1.
3. Walk down column 2: 3, 6. This is the new row 2.

Answer: \[\[1, 4\], \[2, 5\], \[3, 6\]\]

</details>

## The code

```python
class Solution:
    def transpose(self, matrix):
        answer = []
        for c in range(len(matrix[0])):
            new_row = []
            for r in range(len(matrix)):
                new_row.append(matrix[r][c])
            answer.append(new_row)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(m × n)** — every number is copied once.
- Memory: **O(m × n)** — the new grid.

## Common mistake

Making the new grid the same size as the old one. A 2 × 3 grid becomes 3 × 2.

---

[← Matrix Diagonal Sum](../../03-grids/048-matrix-diagonal-sum/) · [All 150 questions](../../README.md) · [Flipping an Image →](../../03-grids/050-flipping-an-image/)
