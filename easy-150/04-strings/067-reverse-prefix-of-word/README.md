# 67. Reverse Prefix of Word

LeetCode 2000 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/reverse-prefix-of-word)

## The question

Find the **first** place where the letter `ch` appears. Turn around the part from the start up to and including that letter. The rest stays the same. If `ch` is not in the word, change nothing.

```text
Input:  word = "abcdef", ch = "d"
Answer: "dcbaef"
```

## The idea

1. `word.find(ch)` gives the index of the first match, or `-1`.
2. Cut the word into two parts: up to and including that letter, and the rest.
3. Flip the first part with `[::-1]` and put them together.

## See it step by step

![Step-by-step picture: Reverse Prefix of Word](steps.svg)

<details>
<summary>The same steps as text</summary>

1. The first "d" is at index 3.
2. Cut after it: "abcd" and "ef".
3. Flip the first part and join: "dcbaef".

Answer: "dcbaef"

</details>

## The code

```python
class Solution:
    def reversePrefix(self, word, ch):
        i = word.find(ch)
        if i == -1:
            return word
        first = word[: i + 1]
        rest = word[i + 1 :]
        return first[::-1] + rest
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — search, cut and join each read the word once.
- Memory: **O(n)** — the new string.

## Common mistake

Writing `word[:i]`. The end of a slice is **not** included, so you need `i + 1`.

---

[← Replace All Digits with Characters](../../04-strings/066-replace-all-digits-with-characters/) · [All 150 questions](../../README.md) · [Reverse Words in a String III →](../../04-strings/068-reverse-words-in-a-string-iii/)
