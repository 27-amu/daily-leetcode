# 117. Baseball Game

LeetCode 682 · Easy · Stacks · [Solve it on LeetCode](https://leetcode.com/problems/baseball-game)

## The question

You write down scores with these commands:

- a number → a new score
- `"+"` → a new score: the sum of the last two scores
- `"D"` → a new score: double the last score
- `"C"` → remove the last score

Return the sum of all scores at the end.

```text
Input:  operations = ["5", "2", "C", "D", "+"]
Answer: 30
```

## The idea

All commands work on the **last** scores. That is exactly what a stack is good at. Just follow the rules one by one.

## See it step by step

![Step-by-step picture: Baseball Game](steps.svg)

<details>
<summary>The same steps as text</summary>

1. New score: 5
2. New score: 2
3. "C": remove the last score.
4. "D": double 5 = 10
5. "+": 5 + 10 = 15

Answer: 30

</details>

## The code

```python
class Solution:
    def calPoints(self, operations):
        stack = []
        for i in range(len(operations)):
            op = operations[i]
            if op == "+":
                stack.append(stack[-1] + stack[-2])
            elif op == "D":
                stack.append(stack[-1] * 2)
            elif op == "C":
                stack.pop()
            else:
                stack.append(int(op))
        return sum(stack)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each command.
- Memory: **O(n)** — the stack.

## Common mistake

Forgetting `int(op)`. The numbers come as text, and `"5" + "2"` is `"52"`.

---

[← Remove All Adjacent Duplicates In String](../../09-stacks/116-remove-all-adjacent-duplicates-in-string/) · [All 150 questions](../../README.md) · [Maximum Nesting Depth of the Parentheses →](../../09-stacks/118-maximum-nesting-depth-of-the-parentheses/)
