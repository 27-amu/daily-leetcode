# 34. Find Words Containing Character

LeetCode 2942 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/find-words-containing-character)

## The question

You get a list of words and one letter `x`. Return the **indexes** of the words that contain that letter.

```text
Input:  words = ["leet", "code", "sun"], x = "e"
Answer: [0, 1]
```

## The idea

Go through the words by index. Python can check for a letter in one go: `if x in word`. If it is there, save the index (not the word).

## See it step by step

![Step-by-step picture: Find Words Containing Character](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Is "e" in "leet"? Yes, save index 0.
2. Is "e" in "code"? Yes, save index 1.
3. Is "e" in "sun"? No.

Answer: \[0, 1\]

</details>

## The code

```python
class Solution:
    def findWordsContaining(self, words, x):
        answer = []
        for i in range(len(words)):
            if x in words[i]:
                answer.append(i)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n × m)** — n words, and each word has up to m letters to look at.
- Memory: **O(n)** — the answer list.

## Common mistake

Saving the word instead of its index.

---

[← Find Minimum Operations to Make All Elements Divisible by Three](../../02-lists/033-find-minimum-operations-to-make-all-elements-divisible-by-three/) · [All 150 questions](../../README.md) · [Find the Highest Altitude →](../../02-lists/035-find-the-highest-altitude/)
