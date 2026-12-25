# 115. Valid Parentheses

LeetCode 20 · Easy · Stacks · [Solve it on LeetCode](https://leetcode.com/problems/valid-parentheses)

## The question

The string has only brackets: `()`, `[]` and `{}`. Return `True` if every bracket is closed by the right partner in the right order.

```text
Input:  s = "([]{})"
Answer: True
```

## The idea

Use a **stack**: a pile where you add and remove only at the top, like a pile of plates.

- Open bracket → put it on the pile.
- Closing bracket → it must match the bracket at the **top**. If it does, remove it. If not, return `False`.

At the end the pile must be empty.

## See it step by step

![Step-by-step picture: Valid Parentheses](steps.svg)

<details>
<summary>The same steps as text</summary>

1. ( opens. Put it on the stack.
2. \[ opens. Put it on the stack.
3. \] closes. The top was \[, its partner. Remove it.
4. { opens. Put it on the stack.
5. } closes. The top was {, its partner. Remove it.
6. ) closes. The top was (, its partner. Remove it.

Answer: True

</details>

## The code

```python
class Solution:
    def isValid(self, s):
        partner = {")": "(", "]": "[", "}": "{"}
        stack = []
        for i in range(len(s)):
            ch = s[i]
            if ch not in partner:
                stack.append(ch)
            elif stack and stack[-1] == partner[ch]:
                stack.pop()
            else:
                return False
        return len(stack) == 0
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each bracket goes on and off the stack once.
- Memory: **O(n)** — the stack.

## Common mistake

Forgetting the last check. For `"(("` the loop finds no mistake, but the stack is not empty.

---

[← Sqrt(x)](../../08-binary-search/114-sqrtx/) · [All 150 questions](../../README.md) · [Remove All Adjacent Duplicates In String →](../../09-stacks/116-remove-all-adjacent-duplicates-in-string/)
