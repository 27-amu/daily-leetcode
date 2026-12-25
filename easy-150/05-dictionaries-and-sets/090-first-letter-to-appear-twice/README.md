# 90. First Letter to Appear Twice

LeetCode 2351 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/first-letter-to-appear-twice)

## The question

Return the first letter that appears **for the second time**. In `"abccbaacz"` it is `c`, because its second c comes before the second b or a.

```text
Input:  s = "abcdd"
Answer: "d"
```

## The idea

Exactly like *Contains Duplicate*: keep a set of seen letters. The first letter that is already in the set is the answer.

## See it step by step

![Step-by-step picture: First Letter to Appear Twice](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Is "a" in the set? No. Put it in.
2. Is "b" in the set? No. Put it in.
3. Is "c" in the set? No. Put it in.
4. Is "d" in the set? No. Put it in.
5. Is "d" in the set? Yes! This is the answer.

Answer: "d"

</details>

## The code

```python
class Solution:
    def repeatedCharacter(self, s):
        seen = set()
        for ch in s:
            if ch in seen:
                return ch
            seen.add(ch)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — we stop as soon as we find it.
- Memory: **O(1)** — at most 26 letters.

## Common mistake

Counting all letters and returning the first with count 2. In `"abba"` the first **second** letter is `b`, not `a`.

---

[← Longest Palindrome](../../05-dictionaries-and-sets/089-longest-palindrome/) · [All 150 questions](../../README.md) · [Destination City →](../../05-dictionaries-and-sets/091-destination-city/)
