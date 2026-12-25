# 73. Remove Trailing Zeros From a String

LeetCode 2710 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/remove-trailing-zeros-from-a-string)

## The question

You get a number as text. Remove all zeros at the **end** and return the text.

```text
Input:  num = "510200"
Answer: "5102"
```

## The idea

Start at the last character. While it is a `"0"`, move one step to the left. Then keep everything up to that place.

Python can do it in one line too: `num.rstrip("0")`.

## See it step by step

![Step-by-step picture: Remove Trailing Zeros From a String](steps.svg)

<details>
<summary>The same steps as text</summary>

1. It is a 0. Move left.
2. It is a 0. Move left.
3. It is "2", not a 0. Stop here.

Answer: "5102"

</details>

## The code

```python
class Solution:
    def removeTrailingZeros(self, num):
        last = len(num) - 1
        while num[last] == "0":
            last -= 1
        return num[: last + 1]
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — in the worst case we walk over the whole text.
- Memory: **O(n)** — the new text.

## Common mistake

Removing **all** zeros. The zero in the middle of `510200` must stay.

---

[← Roman to Integer](../../04-strings/072-roman-to-integer/) · [All 150 questions](../../README.md) · [Contains Duplicate →](../../05-dictionaries-and-sets/074-contains-duplicate/)
