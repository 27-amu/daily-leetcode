# 63. Length of Last Word

LeetCode 58 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/length-of-last-word)

## The question

Return the length of the **last word** in the text. There may be extra spaces at the end.

```text
Input:  s = "my cat  "
Answer: 3
```

## The idea

The last word is at the end, so start there and walk to the left:

1. Skip all spaces at the end.
2. Count letters until you meet a space or the start of the text.

## See it step by step

![Step-by-step picture: Length of Last Word](steps.svg)

<details>
<summary>The same steps as text</summary>

1. A space. Skip it and go left.
2. A space. Skip it and go left.
3. "t" is a letter. Length is 1.
4. "a" is a letter. Length is 2.
5. "c" is a letter. Length is 3.
6. A space. The word is over, stop.

Answer: 3

</details>

## The code

```python
class Solution:
    def lengthOfLastWord(self, s):
        i = len(s) - 1
        while s[i] == " ":
            i -= 1
        length = 0
        while i >= 0 and s[i] != " ":
            length += 1
            i -= 1
        return length
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — in the worst case we walk over the whole text.
- Memory: **O(1)** — two variables.

## Common mistake

Forgetting the spaces at the end. Then you stop at once and return 0.

---

[← Merge Strings Alternately](../../04-strings/062-merge-strings-alternately/) · [All 150 questions](../../README.md) · [Longest Common Prefix →](../../04-strings/064-longest-common-prefix/)
