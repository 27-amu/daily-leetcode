# 66. Replace All Digits with Characters

LeetCode 1844 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/replace-all-digits-with-characters)

## The question

In this string, letters stand on even places and digits on odd places, like `"a1c1"`. Replace each digit with the letter that comes that many places **after** the letter before it. `a` and `1` give `b`.

```text
Input:  s = "a1c3"
Answer: "abcf"
```

## The idea

Go to every odd place. Take the letter on its left and move it forward:

`chr(ord(letter) + number)`

- `ord` turns the letter into a number
- we add the digit
- `chr` turns it back into a letter

## See it step by step

![Step-by-step picture: Replace All Digits with Characters](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Place 0 is a letter. Copy "a".
2. Place 1 is a digit. 1 step after "a" is "b".
3. Place 2 is a letter. Copy "c".
4. Place 3 is a digit. 3 steps after "c" is "f".

Answer: "abcf"

</details>

## The code

```python
class Solution:
    def replaceDigits(self, s):
        answer = ""
        for i in range(len(s)):
            if i % 2 == 0:
                answer += s[i]
            else:
                moved = ord(s[i - 1]) + int(s[i])
                answer += chr(moved)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each character.
- Memory: **O(n)** — the new string.

## Common mistake

Adding the digit as text. `s[i]` is `"1"`, not `1`. Use `int(s[i])`.

---

[← Find the Index of the First Occurrence in a String](../../04-strings/065-find-the-index-of-the-first-occurrence-in-a-string/) · [All 150 questions](../../README.md) · [Reverse Prefix of Word →](../../04-strings/067-reverse-prefix-of-word/)
