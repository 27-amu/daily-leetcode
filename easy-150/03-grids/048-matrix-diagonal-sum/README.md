# 48. Matrix Diagonal Sum

LeetCode 1572 · Easy · Grids · [Solve it on LeetCode](https://leetcode.com/problems/matrix-diagonal-sum)

## The question

You get a square grid of numbers. Add up the numbers on both diagonals (the big X shape). If both diagonals cross in the middle, count the middle number only **once**.

```text
Input:  mat = [[1, 2, 3], [4, 5, 6], [7, 8, 9]]
Answer: 25
```

## The idea

In row `i` there are at most two numbers on the X:

- the main diagonal is at column `i`
- the other diagonal is at column `n - 1 - i`

If these are the same column, it is the middle. Add it once.

## See it step by step

![Step-by-step picture: Matrix Diagonal Sum](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Row 0: add 1 and 3. Total is 4.
2. Row 1: both diagonals meet at 5, so add it once. Total is 9.
3. Row 2: add 9 and 7. Total is 25.

Answer: 25

</details>

## The code

```python
class Solution:
    def diagonalSum(self, mat):
        n = len(mat)
        total = 0
        for i in range(n):
            other = n - 1 - i
            total += mat[i][i]
            if other != i:
                total += mat[i][other]
        return total
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each row.
- Memory: **O(1)** — one total.

## Common mistake

Adding the middle number twice when the grid has an odd size.

---

[← Count Pairs Whose Sum is Less than Target](../../02-lists/047-count-pairs-whose-sum-is-less-than-target/) · [All 150 questions](../../README.md) · [Transpose Matrix →](../../03-grids/049-transpose-matrix/)
