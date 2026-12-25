# 150. Pascal's Triangle

LeetCode 118 · Easy · Dynamic Programming · [Solve it on LeetCode](https://leetcode.com/problems/pascals-triangle)

## The question

Build the first `numRows` rows of Pascal's triangle. Every row starts and ends with 1. Every other number is the sum of the two numbers above it.

```text
Input:  numRows = 5
Answer: [[1], [1, 1], [1, 2, 1], [1, 3, 3, 1], [1, 4, 6, 4, 1]]
```

## The idea

Build one row after another:

1. Start the new row full of 1s.
2. Fill the middle: place `j` is `above[j - 1] + above[j]`.

The first and the last place stay 1.

## See it step by step

![Step-by-step picture: Pascal's Triangle](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Row 0: only a 1.
2. Row 1: two 1s, nothing in the middle.
3. Row 2: 1, then 1+1=2, then 1.
4. Row 3: 1, then 1+2=3, 2+1=3, then 1.
5. Row 4: 1, then 1+3=4, 3+3=6, 3+1=4, then 1.

Answer: \[\[1\], \[1, 1\], \[1, 2, 1\], \[1, 3, 3, 1\], \[1, 4, 6, 4, 1\]\]

</details>

## The code

```python
class Solution:
    def generate(self, numRows):
        triangle = []
        for i in range(numRows):
            row = [1] * (i + 1)
            for j in range(1, i):
                above = triangle[i - 1]
                row[j] = above[j - 1] + above[j]
            triangle.append(row)
        return triangle
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n²)** — the triangle has about n² / 2 numbers.
- Memory: **O(n²)** — we return the whole triangle.

## Common mistake

Filling the first or last place with the formula. They have only one number above, so they are always 1.

---

[← Min Cost Climbing Stairs](../../13-dynamic-programming/149-min-cost-climbing-stairs/) · [All 150 questions](../../README.md)
