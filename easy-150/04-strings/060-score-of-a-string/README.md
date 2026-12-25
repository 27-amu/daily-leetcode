# 60. Score of a String

LeetCode 3110 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/score-of-a-string)

## The question

Every letter has a number (its ASCII code). The score of a string is the sum of the **differences** between each pair of letters that stand next to each other. Return the score.

```text
Input:  s = "hello"
Answer: 13
```

## The idea

For each pair of neighbours:

1. Turn both letters into numbers with `ord`.
2. Subtract them.
3. Use `abs` to remove the minus sign. A distance is never negative.

## See it step by step

![Step-by-step picture: Score of a String](steps.svg)

<details>
<summary>The same steps as text</summary>

1. h is 104, e is 101. The distance is 3. Score: 3
2. e is 101, l is 108. The distance is 7. Score: 10
3. l is 108, l is 108. The distance is 0. Score: 10
4. l is 108, o is 111. The distance is 3. Score: 13

Answer: 13

</details>

## The code

```python
class Solution:
    def scoreOfString(self, s):
        score = 0
        for i in range(len(s) - 1):
            a = ord(s[i])
            b = ord(s[i + 1])
            score += abs(a - b)
        return score
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each pair of neighbours.
- Memory: **O(1)** — a few numbers.

## Common mistake

Looping to the last letter. It has no neighbour on the right, so stop one earlier.

---

[← Split a String in Balanced Strings](../../04-strings/059-split-a-string-in-balanced-strings/) · [All 150 questions](../../README.md) · [Determine if String Halves Are Alike →](../../04-strings/061-determine-if-string-halves-are-alike/)
