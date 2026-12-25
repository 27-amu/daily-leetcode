# 14. A Number After a Double Reversal

LeetCode 2119 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/a-number-after-a-double-reversal)

## The question

Reverse the digits of `num`, then reverse them again. Zeros at the front disappear (reversing 120 gives 21, not 021). Return `True` if you get the same number back.

```text
Input:  num = 1800
Answer: False
```

## The idea

Try some numbers by hand:

- 526 → 625 → 526. Same.
- 1800 → 81 → 18. Different! The zeros at the end were lost.

So the answer is `False` only when the number **ends in 0**. The one exception is `0` itself.

## See it step by step

![Step-by-step picture: A Number After a Double Reversal](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Look at the last digit of 1800. It is 0.
2. It is 0, so it gets lost when we reverse. 1800 → 81 → 18

Answer: False

</details>

## The code

```python
class Solution:
    def isSameAfterReversals(self, num):
        if num == 0:
            return True
        last_digit = num % 10
        return last_digit != 0
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(1)** — we only look at the last digit.
- Memory: **O(1)** — nothing extra is stored.

## Common mistake

Forgetting `num = 0`. It ends in 0, but reversing it changes nothing, so the answer is `True`.

---

[← Harshad Number](../../01-first-steps/013-harshad-number/) · [All 150 questions](../../README.md) · [Palindrome Number →](../../01-first-steps/015-palindrome-number/)
