# 72. Roman to Integer

LeetCode 13 · Easy · Strings · [Solve it on LeetCode](https://leetcode.com/problems/roman-to-integer)

## The question

Turn a Roman number into a normal number. I = 1, V = 5, X = 10, L = 50, C = 100, D = 500, M = 1000. Watch out: IV is 4 and IX is 9.

```text
Input:  s = "MCMIV"
Answer: 1904
```

## The idea

Normally you just add the values: `VI` = 5 + 1 = 6.

But when a **smaller** value stands before a **bigger** one, you subtract it: `IV` = −1 + 5 = 4.

So for each letter, look at the next letter:

- next one is bigger → subtract this value
- otherwise → add this value

## See it step by step

![Step-by-step picture: Roman to Integer](steps.svg)

<details>
<summary>The same steps as text</summary>

1. M = 1000. Add it. Total: 1000
2. C = 100 is smaller than the next one (M). Subtract it. Total: 900
3. M = 1000. Add it. Total: 1900
4. I = 1 is smaller than the next one (V). Subtract it. Total: 1899
5. V = 5. Add it. Total: 1904

Answer: 1904

</details>

## The code

```python
class Solution:
    def romanToInt(self, s):
        value = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}
        total = 0
        for i in range(len(s)):
            now = value[s[i]]
            if i + 1 < len(s) and now < value[s[i + 1]]:
                total -= now
            else:
                total += now
        return total
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each letter.
- Memory: **O(1)** — the table always has 7 entries.

## Common mistake

Forgetting `i + 1 < len(s)`. The last letter has no next letter, so you would get an index error.

---

[← Consecutive Characters](../../04-strings/071-consecutive-characters/) · [All 150 questions](../../README.md) · [Remove Trailing Zeros From a String →](../../04-strings/073-remove-trailing-zeros-from-a-string/)
