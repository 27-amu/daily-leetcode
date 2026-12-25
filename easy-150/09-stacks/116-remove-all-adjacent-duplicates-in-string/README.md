# 116. Remove All Adjacent Duplicates In String

LeetCode 1047 · Easy · Stacks · [Solve it on LeetCode](https://leetcode.com/problems/remove-all-adjacent-duplicates-in-string)

## The question

When two equal letters stand next to each other, remove both. Repeat until there is nothing more to remove. Return what is left.

```text
Input:  s = "abbaca"
Answer: "ca"
```

## The idea

Build the result with a stack.

- The new letter is the same as the top → they are a pair. Remove the top and skip the new letter.
- Otherwise → put the new letter on top.

New pairs that appear after a removal are found by themselves.

## See it step by step

![Step-by-step picture: Remove All Adjacent Duplicates In String](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Put "a" on the stack.
2. Put "b" on the stack.
3. "b" is the same as the top. Remove both.
4. "a" is the same as the top. Remove both.
5. Put "c" on the stack.
6. Put "a" on the stack.

Answer: "ca"

</details>

## The code

```python
class Solution:
    def removeDuplicates(self, s):
        stack = []
        for i in range(len(s)):
            if stack and stack[-1] == s[i]:
                stack.pop()
            else:
                stack.append(s[i])
        return "".join(stack)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each letter goes on and off once.
- Memory: **O(n)** — the stack.

## Common mistake

Going through the string again and again until nothing changes. It works but is slow: O(n²).

---

[← Valid Parentheses](../../09-stacks/115-valid-parentheses/) · [All 150 questions](../../README.md) · [Baseball Game →](../../09-stacks/117-baseball-game/)
