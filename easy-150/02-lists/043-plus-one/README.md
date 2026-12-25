# 43. Plus One

LeetCode 66 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/plus-one)

## The question

A big number is stored as a list of digits: 129 is `[1, 2, 9]`. Add 1 to it and return the new list.

```text
Input:  digits = [1, 2, 9, 9]
Answer: [1, 3, 0, 0]
```

## The idea

Do it like on paper, from the **right**:

- If the digit is less than 9, add 1 and you are done.
- If the digit is 9, it becomes 0 and you carry 1 to the next digit on the left.

If every digit was 9 (like 999), you end with only zeros. Put a 1 in front: 1000.

## See it step by step

![Step-by-step picture: Plus One](steps.svg)

<details>
<summary>The same steps as text</summary>

1. This digit is 9. It becomes 0, and we carry 1 to the left.
2. This digit is 9. It becomes 0, and we carry 1 to the left.
3. This digit is less than 9. Add 1 to get 3. Done, nothing to carry.

Answer: \[1, 3, 0, 0\]

</details>

## The code

```python
class Solution:
    def plusOne(self, digits):
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — in the worst case we visit every digit.
- Memory: **O(1)** — we change the same list. (Only 999... needs a new one.)

## Common mistake

Forgetting the case where all digits are 9. `[9, 9]` must become `[1, 0, 0]`.

---

[← Largest Number At Least Twice of Others](../../02-lists/042-largest-number-at-least-twice-of-others/) · [All 150 questions](../../README.md) · [Monotonic Array →](../../02-lists/044-monotonic-array/)
