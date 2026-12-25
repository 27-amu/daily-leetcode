# 56. Jewels and Stones

LeetCode 771 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/jewels-and-stones)

## The question

Each letter in `jewels` is a type of stone that is a jewel. Each letter in `stones` is a stone you have. Count how many of your stones are jewels. Capital and small letters are different.

```text
Input:  jewels = "aA", stones = "aAbbA"
Answer: 3
```

## The idea

Put all jewel letters in a **set**. A set answers "is this letter in here?" very fast, no matter how big it is.

Then look at each stone and count the ones that are in the set.

## See it step by step

![Step-by-step picture: Jewels and Stones](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Is "a" a jewel? Yes, count it.
2. Is "A" a jewel? Yes, count it.
3. Is "b" a jewel? No.
4. Is "b" a jewel? No.
5. Is "A" a jewel? Yes, count it.

Answer: 3

</details>

## The code

```python
class Solution:
    def numJewelsInStones(self, jewels, stones):
        jewel_set = set(jewels)
        count = 0
        for i in range(len(stones)):
            if stones[i] in jewel_set:
                count += 1
        return count
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(j + s)** — read the jewels once and the stones once.
- Memory: **O(j)** — the set of jewels.

## Common mistake

Mixing up the two strings. We loop over the **stones**.

---

[← To Lower Case](../../04-strings/055-to-lower-case/) · [All 150 questions](../../README.md) · [Goal Parser Interpretation →](../../04-strings/057-goal-parser-interpretation/)
