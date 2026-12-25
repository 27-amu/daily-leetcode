# 53. Island Perimeter

LeetCode 463 · Easy · Grids · [Solve it on LeetCode](https://leetcode.com/problems/island-perimeter)

## The question

The grid is a map: 1 is land, 0 is water. All land is one island. Each cell is a square with side 1. Return the length of the island's edge (its perimeter).

```text
Input:  grid = [[0, 1, 0], [1, 1, 1], [0, 1, 0]]
Answer: 12
```

## The idea

Count the sides:

- Each land cell has 4 sides. Add 4.
- If two land cells touch, the side between them is not an edge any more. It is lost for **both** cells, so take away 2.

To count each touching pair only once, look only **up** and **left**.

## See it step by step

![Step-by-step picture: Island Perimeter](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Land. It touches 0 land cells (up or left): add 4 − 0 = 4.
2. Land. It touches 0 land cells (up or left): add 4 − 0 = 4.
3. Land. It touches 2 land cells (up or left): add 4 − 4 = 0.
4. Land. It touches 1 land cell (up or left): add 4 − 2 = 2.
5. Land. It touches 1 land cell (up or left): add 4 − 2 = 2.

Answer: 12

</details>

## The code

```python
class Solution:
    def islandPerimeter(self, grid):
        edge = 0
        for r in range(len(grid)):
            for c in range(len(grid[0])):
                if grid[r][c] == 1:
                    touching = 0
                    if r > 0 and grid[r - 1][c] == 1:
                        touching += 1
                    if c > 0 and grid[r][c - 1] == 1:
                        touching += 1
                    edge += 4 - 2 * touching
        return edge
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(m × n)** — we visit each cell once.
- Memory: **O(1)** — one counter.

## Common mistake

Looking in all four directions and taking away 2 each time. Then every shared side is counted twice.

---

[← Toeplitz Matrix](../../03-grids/052-toeplitz-matrix/) · [All 150 questions](../../README.md) · [Defanging an IP Address →](../../04-strings/054-defanging-an-ip-address/)
