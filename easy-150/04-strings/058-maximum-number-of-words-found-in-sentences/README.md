# 58. Maximum Number of Words Found in Sentences

LeetCode 2114 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/maximum-number-of-words-found-in-sentences)

## The question

You get a list of sentences. The words are separated by one space. Return the biggest number of words in one sentence.

```text
Input:  sentences = ["I like tea", "we both code every day", "hello there"]
Answer: 5
```

## The idea

In a sentence, the number of words is always **one more** than the number of spaces. (`"I like tea"` has 2 spaces and 3 words.)

Python can also cut the sentence into words: `sentence.split()` gives a list. Its length is the number of words.

## See it step by step

![Step-by-step picture: Maximum Number of Words Found in Sentences](steps.svg)

<details>
<summary>The same steps as text</summary>

1. This sentence has 3 words. The best so far is 3.
2. This sentence has 5 words. The best so far is 5.
3. This sentence has 2 words. The best so far is 5.

Answer: 5

</details>

## The code

```python
class Solution:
    def mostWordsFound(self, sentences):
        best = 0
        for sentence in sentences:
            words = sentence.split()
            best = max(best, len(words))
        return best
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(total letters)** — every character is read once.
- Memory: **O(n)** — the words of one sentence.

## Common mistake

Counting the spaces and forgetting to add 1.

---

[← Goal Parser Interpretation](../../04-strings/057-goal-parser-interpretation/) · [All 150 questions](../../README.md) · [Split a String in Balanced Strings →](../../04-strings/059-split-a-string-in-balanced-strings/)
