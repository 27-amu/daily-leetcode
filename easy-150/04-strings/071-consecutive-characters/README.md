# 71. Consecutive Characters

LeetCode 1446 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/consecutive-characters)

## The question

Return the length of the longest part of the string that uses only **one letter**. In `"leetcode"` it is `"ee"`, so the answer is 2.

```text
Input:  s = "abbbcc"
Answer: 3
```

## The idea

This is like *Max Consecutive Ones*, but we compare each letter with the one **before** it:

- same letter → the row grows by 1
- different letter → a new row starts, with length **1** (not 0, because the new letter itself counts)

## See it step by step

![Step-by-step picture: Consecutive Characters](steps.svg)

<details>
<summary>The same steps as text</summary>

1. "b" is different from "a". Row length: 1. Best: 1
2. "b" is the same as "b". Row length: 2. Best: 2
3. "b" is the same as "b". Row length: 3. Best: 3
4. "c" is different from "b". Row length: 1. Best: 3
5. "c" is the same as "c". Row length: 2. Best: 3

Answer: 3

</details>

## The code

```python
class Solution:
    def maxPower(self, s):
        streak = 1
        best = 1
        for i in range(1, len(s)):
            if s[i] == s[i - 1]:
                streak += 1
            else:
                streak = 1
            best = max(best, streak)
        return best
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the string.
- Memory: **O(1)** — two counters.

## Common mistake

Starting the counters at 0. A string with one letter has the answer 1.

---

[← Robot Return to Origin](../../04-strings/070-robot-return-to-origin/) · [All 150 questions](../../README.md) · [Roman to Integer →](../../04-strings/072-roman-to-integer/)
