# 118. Maximum Nesting Depth of the Parentheses

LeetCode 1614 · Easy · Stacks · [Solve it on LeetCode](https://leetcode.com/problems/maximum-nesting-depth-of-the-parentheses)

## The question

The text has brackets inside brackets. Return how **deep** they go. In `"(1+(2*3))"` the deepest number is inside 2 brackets, so the answer is 2.

```text
Input:  s = "(1+(2*3))"
Answer: 2
```

## The idea

You do not need a real stack. You only need its **size**:

- `(` → one level deeper: add 1
- `)` → one level back: take away 1

Remember the biggest number you reach.

## See it step by step

![Step-by-step picture: Maximum Nesting Depth of the Parentheses](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Open: go one level deeper. Depth: 1
2. Open: go one level deeper. Depth: 2
3. Close: go one level back. Depth: 1
4. Close: go one level back. Depth: 0

Answer: 2

</details>

## The code

```python
class Solution:
    def maxDepth(self, s):
        depth = 0
        deepest = 0
        for i in range(len(s)):
            if s[i] == "(":
                depth += 1
                deepest = max(deepest, depth)
            elif s[i] == ")":
                depth -= 1
        return deepest
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the text.
- Memory: **O(1)** — two counters.

## Common mistake

Counting all open brackets. `"()()"` has two, but the depth is only 1.

---

[← Baseball Game](../../09-stacks/117-baseball-game/) · [All 150 questions](../../README.md) · [Backspace String Compare →](../../09-stacks/119-backspace-string-compare/)
