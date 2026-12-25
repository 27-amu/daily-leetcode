# 55. To Lower Case

LeetCode 709 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/to-lower-case)

## The question

Change every capital letter in the text to a small letter. Return the result.

```text
Input:  s = "HeLLo"
Answer: "hello"
```

## The idea

Python has `s.lower()`. But it is good to know how it works inside.

Every letter has a number (its ASCII code). `A` is 65 and `a` is 97. The difference is always **32**. So: capital letter + 32 = small letter.

- `ord("A")` gives 65
- `chr(97)` gives `"a"`

## See it step by step

![Step-by-step picture: To Lower Case](steps.svg)

<details>
<summary>The same steps as text</summary>

1. "H" is a capital (72). 72 + 32 = 104, which is "h".
2. "e" is already small. Copy it.
3. "L" is a capital (76). 76 + 32 = 108, which is "l".
4. "L" is a capital (76). 76 + 32 = 108, which is "l".
5. "o" is already small. Copy it.

Answer: "hello"

</details>

## The code

```python
class Solution:
    def toLowerCase(self, s):
        answer = ""
        for ch in s:
            if "A" <= ch <= "Z":
                answer += chr(ord(ch) + 32)
            else:
                answer += ch
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each letter.
- Memory: **O(n)** — the new string.

## Common mistake

Adding 32 to everything. Small letters, numbers and symbols must stay as they are.

---

[← Defanging an IP Address](../../04-strings/054-defanging-an-ip-address/) · [All 150 questions](../../README.md) · [Jewels and Stones →](../../04-strings/056-jewels-and-stones/)
