# 50. Flipping an Image

LeetCode 832 · Easy · Grids · [Solve it on LeetCode](https://leetcode.com/problems/flipping-an-image)

## The question

An image is a grid of 0s and 1s. First turn every row backwards. Then change every 0 to 1 and every 1 to 0. Return the result.

```text
Input:  image = [[1, 1, 0], [1, 0, 1]]
Answer: [[1, 0, 0], [0, 1, 0]]
```

## The idea

Do each row in two small steps:

1. `row[::-1]` gives the row backwards.
2. `1 - x` swaps the value: `1 - 0 = 1` and `1 - 1 = 0`.

## See it step by step

![Step-by-step picture: Flipping an Image](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Row 0: turn it backwards.
2. Swap 0 and 1. This row is done.
3. Row 1: turn it backwards.
4. Swap 0 and 1. This row is done.

Answer: \[\[1, 0, 0\], \[0, 1, 0\]\]

</details>

## The code

```python
class Solution:
    def flipAndInvertImage(self, image):
        answer = []
        for row in image:
            flipped = row[::-1]
            inverted = [1 - x for x in flipped]
            answer.append(inverted)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n²)** — every cell is visited once.
- Memory: **O(n²)** — the new image.

## Common mistake

Using `row.reverse()` like it returns a list. It changes the row in place and returns `None`.

---

[← Transpose Matrix](../../03-grids/049-transpose-matrix/) · [All 150 questions](../../README.md) · [Count Negative Numbers in a Sorted Matrix →](../../03-grids/051-count-negative-numbers-in-a-sorted-matrix/)
