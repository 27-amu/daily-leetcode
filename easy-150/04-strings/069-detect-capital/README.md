# 69. Detect Capital

LeetCode 520 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/detect-capital)

## The question

A word uses capitals correctly if **one** of these is true:

1. All letters are capital: `USA`
2. No letter is capital: `code`
3. Only the first letter is capital: `India`

Return `True` if the word is correct.

```text
Input:  word = "FlaG"
Answer: False
```

## The idea

Count the capital letters. That one number is enough to check all three cases:

1. count = length of the word
2. count = 0
3. count = 1 **and** the first letter is capital

## See it step by step

![Step-by-step picture: Detect Capital](steps.svg)

<details>
<summary>The same steps as text</summary>

1. "F" is a capital. Capitals so far: 1
2. "l" is small. Capitals so far: 1
3. "a" is small. Capitals so far: 1
4. "G" is a capital. Capitals so far: 2
5. 2 of 4 letters are capital, and the first letter is capital. Wrong.

Answer: False

</details>

## The code

```python
class Solution:
    def detectCapitalUse(self, word):
        capitals = 0
        for i in range(len(word)):
            if word[i].isupper():
                capitals += 1
        if capitals == len(word) or capitals == 0:
            return True
        return capitals == 1 and word[0].isupper()
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the word.
- Memory: **O(1)** — one counter.

## Common mistake

Checking only `capitals == 1` for case 3. In `"fLag"` there is one capital, but in the wrong place.

---

[← Reverse Words in a String III](../../04-strings/068-reverse-words-in-a-string-iii/) · [All 150 questions](../../README.md) · [Robot Return to Origin →](../../04-strings/070-robot-return-to-origin/)
