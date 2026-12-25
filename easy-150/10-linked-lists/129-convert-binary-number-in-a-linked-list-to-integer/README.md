# 129. Convert Binary Number in a Linked List to Integer

LeetCode 1290 · Easy · Linked Lists · [Solve it on LeetCode](https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer)

## The question

Each node holds 0 or 1. Together they are a number in binary, like 1 → 0 → 1 = 5. Return the normal number.

```text
Input:  head = 1 → 0 → 1 → 1 → None
Answer: 11
```

## The idea

Read the bits from left to right. When a new bit comes, everything before it moves one place to the left. In binary, that means **times 2**.

So for every node: `value = value * 2 + bit`.

(It is the same in our normal numbers: to go from 12 to 125, you do 12 × 10 + 5.)

## See it step by step

![Step-by-step picture: Convert Binary Number in a Linked List to Integer](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 0 × 2 + 1 = 1
2. 1 × 2 + 0 = 2
3. 2 × 2 + 1 = 5
4. 5 × 2 + 1 = 11

Answer: 11

</details>

## The code

```python
class Solution:
    def getDecimalValue(self, head):
        value = 0
        now = head
        while now:
            value = value * 2 + now.val
            now = now.next
        return value
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each node is visited once.
- Memory: **O(1)** — one number.

## Common mistake

Reading the bits from the wrong side. The **first** node is the biggest bit.

---

[← Remove Linked List Elements](../../10-linked-lists/128-remove-linked-list-elements/) · [All 150 questions](../../README.md) · [Root Equals Sum of Children →](../../11-trees/130-root-equals-sum-of-children/)
