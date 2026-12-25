# 54. Defanging an IP Address

LeetCode 1108 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/defanging-an-ip-address)

## The question

You get an IP address like `"1.1.1.1"`. Replace every dot `.` with `[.]` and return the new text.

```text
Input:  address = "1.2.30"
Answer: "1[.]2[.]30"
```

## The idea

Read the letters one by one and build a new string:

- a dot → add `[.]`
- anything else → add it as it is

In Python, `address.replace(".", "[.]")` does the same in one line.

## See it step by step

![Step-by-step picture: Defanging an IP Address](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Read "1". Copy it.
2. Read ".". It is a dot, so add \[.\]
3. Read "2". Copy it.
4. Read ".". It is a dot, so add \[.\]
5. Read "3". Copy it.
6. Read "0". Copy it.

Answer: "1\[.\]2\[.\]30"

</details>

## The code

```python
class Solution:
    def defangIPaddr(self, address):
        answer = ""
        for ch in address:
            if ch == ".":
                answer += "[.]"
            else:
                answer += ch
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each character.
- Memory: **O(n)** — the new string.

## Common mistake

Trying to change the string itself. Strings in Python cannot be changed; you must build a new one.

---

[← Island Perimeter](../../03-grids/053-island-perimeter/) · [All 150 questions](../../README.md) · [To Lower Case →](../../04-strings/055-to-lower-case/)
