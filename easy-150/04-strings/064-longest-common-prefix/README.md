# 64. Longest Common Prefix

LeetCode 14 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/longest-common-prefix)

## The question

Return the longest beginning that **all** words share. If they share nothing, return an empty string `""`.

```text
Input:  strs = ["flower", "flow", "flight"]
Answer: "fl"
```

## The idea

Start with a brave guess: the whole first word is the prefix.

Then check it against each other word. While the word does not start with your guess, cut off the last letter of the guess. What remains at the end fits every word.

## See it step by step

![Step-by-step picture: Longest Common Prefix](steps.svg)

<details>
<summary>The same steps as text</summary>

1. First guess: the whole word "flower".
2. "flow" does not start with "flower". Cut one letter: "flowe".
3. "flow" does not start with "flowe". Cut one letter: "flow".
4. "flow" starts with "flow". Good, go on.
5. "flight" does not start with "flow". Cut one letter: "flo".
6. "flight" does not start with "flo". Cut one letter: "fl".
7. "flight" starts with "fl". Good, go on.

Answer: "fl"

</details>

## The code

```python
class Solution:
    def longestCommonPrefix(self, strs):
        prefix = strs[0]
        for word in strs[1:]:
            while not word.startswith(prefix):
                prefix = prefix[:-1]
        return prefix
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(total letters)** — in the worst case we compare every letter.
- Memory: **O(m)** — the guess. m is the length of the first word.

## Common mistake

Forgetting that the answer can be empty. `["dog", "car"]` gives `""`. Every word starts with `""`, so the loop stops safely.

---

[← Length of Last Word](../../04-strings/063-length-of-last-word/) · [All 150 questions](../../README.md) · [Find the Index of the First Occurrence in a String →](../../04-strings/065-find-the-index-of-the-first-occurrence-in-a-string/)
