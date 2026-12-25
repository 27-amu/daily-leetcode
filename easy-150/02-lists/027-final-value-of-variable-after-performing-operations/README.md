# 27. Final Value of Variable After Performing Operations

LeetCode 2011 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/final-value-of-variable-after-performing-operations)

## The question

A tiny language has one variable `X` that starts at 0. `"++X"` and `"X++"` add 1. `"--X"` and `"X--"` take away 1. Run all operations and return the final value.

```text
Input:  operations = ["--X", "X++", "++X"]
Answer: 1
```

## The idea

You do not need to check four different words. Just look for the sign: if the text contains `+`, add 1. Otherwise take away 1.

## See it step by step

![Step-by-step picture: Final Value of Variable After Performing Operations](steps.svg)

<details>
<summary>The same steps as text</summary>

1. "--X" has a minus, so take away 1. X is now -1.
2. "X++" has a plus, so add 1. X is now 0.
3. "++X" has a plus, so add 1. X is now 1.

Answer: 1

</details>

## The code

```python
class Solution:
    def finalValueAfterOperations(self, operations):
        x = 0
        for op in operations:
            if "+" in op:
                x += 1
            else:
                x -= 1
        return x
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each operation.
- Memory: **O(1)** — one variable.

## Common mistake

Comparing only with `"++X"` and forgetting `"X++"`. Both mean the same here.

---

[← Shuffle the Array](../../02-lists/026-shuffle-the-array/) · [All 150 questions](../../README.md) · [Number of Good Pairs →](../../02-lists/028-number-of-good-pairs/)
