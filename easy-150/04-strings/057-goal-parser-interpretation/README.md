# 57. Goal Parser Interpretation

LeetCode 1678 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/goal-parser-interpretation)

## The question

A robot reads this language: `"G"` means G, `"()"` means o, and `"(al)"` means al. Translate the whole command.

```text
Input:  command = "G()(al)"
Answer: "Goal"
```

## The idea

Read from left to right.

- See `G` → add `G`, move 1 place.
- See `(` → look at the next character:
  - `)` → it was `()`. Add `o`, move 2 places.
  - `a` → it was `(al)`. Add `al`, move 4 places.

## See it step by step

![Step-by-step picture: Goal Parser Interpretation](steps.svg)

<details>
<summary>The same steps as text</summary>

1. See G. Add "G" and move 1 place.
2. See (). Add "o" and move 2 places.
3. See (al). Add "al" and move 4 places.

Answer: "Goal"

</details>

## The code

```python
class Solution:
    def interpret(self, command):
        answer = ""
        i = 0
        while i < len(command):
            if command[i] == "G":
                answer += "G"
                i += 1
            elif command[i + 1] == ")":
                answer += "o"
                i += 2
            else:
                answer += "al"
                i += 4
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — we pass over each character once.
- Memory: **O(n)** — the new string.

## Common mistake

Always moving 1 place. Then you read the inside of `(al)` again as new commands.

---

[← Jewels and Stones](../../04-strings/056-jewels-and-stones/) · [All 150 questions](../../README.md) · [Maximum Number of Words Found in Sentences →](../../04-strings/058-maximum-number-of-words-found-in-sentences/)
