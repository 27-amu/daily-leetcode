# 62. Merge Strings Alternately

LeetCode 1768 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/merge-strings-alternately)

## The question

Mix two words by taking letters in turn: first from `word1`, then from `word2`, and so on. If one word is longer, put its extra letters at the end.

```text
Input:  word1 = "ab", word2 = "pqrs"
Answer: "apbqrs"
```

## The idea

Use one index `i` for both words. At every step:

- if `word1` still has a letter at `i`, take it
- if `word2` still has a letter at `i`, take it

Go on until the longer word is finished. The extra letters are added by themselves.

## See it step by step

![Step-by-step picture: Merge Strings Alternately](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Take "a", then "p".
2. Take "b", then "q".
3. word1 is finished. Take "r".
4. word1 is finished. Take "s".

Answer: "apbqrs"

</details>

## The code

```python
class Solution:
    def mergeAlternately(self, word1, word2):
        answer = ""
        for i in range(max(len(word1), len(word2))):
            if i < len(word1):
                answer += word1[i]
            if i < len(word2):
                answer += word2[i]
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n + m)** — each letter is copied once.
- Memory: **O(n + m)** — the new word.

## Common mistake

Stopping when the **shorter** word ends. The extra letters are then lost.

---

[← Determine if String Halves Are Alike](../../04-strings/061-determine-if-string-halves-are-alike/) · [All 150 questions](../../README.md) · [Length of Last Word →](../../04-strings/063-length-of-last-word/)
