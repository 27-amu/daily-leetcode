# 68. Reverse Words in a String III

LeetCode 557 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/reverse-words-in-a-string-iii)

## The question

Turn around the letters of **each word**, but keep the words in the same order. `"hi you"` becomes `"ih uoy"`.

```text
Input:  s = "code is fun"
Answer: "edoc si nuf"
```

## The idea

Three tools that you will use again and again:

1. `s.split(" ")` cuts the sentence into words.
2. `word[::-1]` turns one word around.
3. `" ".join(words)` puts the words back together with spaces.

## See it step by step

![Step-by-step picture: Reverse Words in a String III](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Cut the sentence into words.
2. Flip word 0: "code" → "edoc"
3. Flip word 1: "is" → "si"
4. Flip word 2: "fun" → "nuf"
5. Join the words with spaces.

Answer: "edoc si nuf"

</details>

## The code

```python
class Solution:
    def reverseWords(self, s):
        words = s.split(" ")
        for i in range(len(words)):
            words[i] = words[i][::-1]
        return " ".join(words)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each letter is read a few times.
- Memory: **O(n)** — the list of words.

## Common mistake

Flipping the whole sentence. Then the words are in the wrong order too.

---

[← Reverse Prefix of Word](../../04-strings/067-reverse-prefix-of-word/) · [All 150 questions](../../README.md) · [Detect Capital →](../../04-strings/069-detect-capital/)
