# 59. Split a String in Balanced Strings

LeetCode 1221 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/split-a-string-in-balanced-strings)

## The question

The string has only `L` and `R`, with the same amount of each. Cut it into as many pieces as possible so that **every piece** has the same number of L and R. Return how many pieces.

```text
Input:  s = "RLRRLL"
Answer: 2
```

## The idea

Keep one number called `balance`:

- `L` → add 1
- `R` → take away 1

When `balance` is 0, we have seen equally many L and R. That is the earliest moment to cut. Cutting as early as possible gives the most pieces.

## See it step by step

![Step-by-step picture: Split a String in Balanced Strings](steps.svg)

<details>
<summary>The same steps as text</summary>

1. R: balance is -1.
2. L: balance is 0. Cut here! Pieces: 1
3. R: balance is -1.
4. R: balance is -2.
5. L: balance is -1.
6. L: balance is 0. Cut here! Pieces: 2

Answer: 2

</details>

## The code

```python
class Solution:
    def balancedStringSplit(self, s):
        balance = 0
        pieces = 0
        for i in range(len(s)):
            if s[i] == "L":
                balance += 1
            else:
                balance -= 1
            if balance == 0:
                pieces += 1
        return pieces
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the string.
- Memory: **O(1)** — two counters.

## Common mistake

Resetting something after each cut. `balance` is already 0, so nothing to reset.

---

[← Maximum Number of Words Found in Sentences](../../04-strings/058-maximum-number-of-words-found-in-sentences/) · [All 150 questions](../../README.md) · [Score of a String →](../../04-strings/060-score-of-a-string/)
