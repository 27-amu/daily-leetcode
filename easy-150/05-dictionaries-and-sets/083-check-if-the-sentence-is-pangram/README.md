# 83. Check if the Sentence Is Pangram

LeetCode 1832 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/check-if-the-sentence-is-pangram)

## The question

A *pangram* is a sentence that uses every letter from a to z at least once. Return `True` if the sentence is a pangram. (It has only small letters and no spaces.)

```text
Input:  sentence = "leetcode"
Answer: False
```

## The idea

Put all letters into a set. Repeated letters disappear. If 26 letters are left, every letter of the alphabet is there.

## See it step by step

![Step-by-step picture: Check if the Sentence Is Pangram](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Put all letters in a set. 8 letters become 6 different ones.
2. 6 is not 26, so this is not a pangram. Missing: a, b, f, g, h, i ...

Answer: False

</details>

## The code

```python
class Solution:
    def checkIfPangram(self, sentence):
        letters = set(sentence)
        return len(letters) == 26
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each letter goes into the set once.
- Memory: **O(1)** — the set can never have more than 26 letters.

## Common mistake

Checking `len(sentence) == 26`. A sentence can be long and still miss some letters.

---

[← Unique Number of Occurrences](../../05-dictionaries-and-sets/082-unique-number-of-occurrences/) · [All 150 questions](../../README.md) · [Sum of Unique Elements →](../../05-dictionaries-and-sets/084-sum-of-unique-elements/)
