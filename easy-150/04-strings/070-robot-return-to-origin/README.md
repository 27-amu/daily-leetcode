# 70. Robot Return to Origin

LeetCode 657 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/robot-return-to-origin)

## The question

A robot starts at point (0, 0). Each letter moves it one step: `U` up, `D` down, `L` left, `R` right. Return `True` if it ends where it started.

```text
Input:  moves = "RUL"
Answer: False
```

## The idea

Keep two numbers: `x` (left and right) and `y` (up and down). Change them for every move. At the end check that both are 0.

## See it step by step

![Step-by-step picture: Robot Return to Origin](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Right. The robot is at (1, 0).
2. Up. The robot is at (1, 1).
3. Left. The robot is at (0, 1).

Answer: False

</details>

## The code

```python
class Solution:
    def judgeCircle(self, moves):
        x = 0
        y = 0
        for i in range(len(moves)):
            if moves[i] == "U":
                y += 1
            elif moves[i] == "D":
                y -= 1
            elif moves[i] == "R":
                x += 1
            else:
                x -= 1
        return x == 0 and y == 0
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each move.
- Memory: **O(1)** — two numbers.

## Common mistake

Using one counter for everything. `"UL"` is not the same as going back.

---

[← Detect Capital](../../04-strings/069-detect-capital/) · [All 150 questions](../../README.md) · [Consecutive Characters →](../../04-strings/071-consecutive-characters/)
