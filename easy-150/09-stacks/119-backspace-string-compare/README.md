# 119. Backspace String Compare

LeetCode 844 · Easy · Stacks · [Solve it on LeetCode](https://leetcode.com/problems/backspace-string-compare)

## The question

In these strings `#` means the **backspace** key: it deletes the letter before it. Return `True` if both strings give the same text after typing.

```text
Input:  s = "ab#c", t = "ad#c"
Answer: True
```

## The idea

Write a small helper that "types" a string on a stack:

- a letter → put it on the stack
- `#` → remove the top letter (if there is one)

Type both strings and compare the results. A helper saves you from writing the same code two times.

## See it step by step

![Step-by-step picture: Backspace String Compare](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Typing "ab\#c": press "a".
2. Typing "ab\#c": press "b".
3. Typing "ab\#c": backspace! Delete the last letter.
4. Typing "ab\#c": press "c".
5. Typing "ad\#c": press "a".
6. Typing "ad\#c": press "d".
7. Typing "ad\#c": backspace! Delete the last letter.
8. Typing "ad\#c": press "c".
9. Compare both results. They are the same.

Answer: True

</details>

## The code

```python
class Solution:
    def backspaceCompare(self, s, t):
        def type_text(text):
            stack = []
            for ch in text:
                if ch != "#":
                    stack.append(ch)
                elif stack:
                    stack.pop()
            return stack

        return type_text(s) == type_text(t)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n + m)** — each key is typed once.
- Memory: **O(n + m)** — the two stacks.

## Common mistake

Pressing backspace on empty text. `pop()` on an empty list is an error, so check `elif stack` first.

---

[← Maximum Nesting Depth of the Parentheses](../../09-stacks/118-maximum-nesting-depth-of-the-parentheses/) · [All 150 questions](../../README.md) · [Next Greater Element I →](../../09-stacks/120-next-greater-element-i/)
