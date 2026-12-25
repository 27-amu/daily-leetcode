# 21. Concatenation of Array

LeetCode 1929 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/concatenation-of-array)

## The question

You get a list `nums`. Return a new list that has `nums` two times in a row. For example `[1, 2]` becomes `[1, 2, 1, 2]`.

```text
Input:  nums = [1, 2, 3]
Answer: [1, 2, 3, 1, 2, 3]
```

## The idea

Make an empty list. Walk through `nums` and copy every number. Then do the same walk **one more time**.

In Python you can also write `nums + nums`. The loop shows you what happens inside.

## See it step by step

![Step-by-step picture: Concatenation of Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Round 1: copy 1
2. Round 1: copy 2
3. Round 1: copy 3
4. Round 2: copy 1
5. Round 2: copy 2
6. Round 2: copy 3

Answer: \[1, 2, 3, 1, 2, 3\]

</details>

## The code

```python
class Solution:
    def getConcatenation(self, nums):
        answer = []
        for round_number in range(2):
            for x in nums:
                answer.append(x)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — we copy 2 × n numbers.
- Memory: **O(n)** — the new list has 2 × n numbers.

## Common mistake

Adding to `nums` while you loop over `nums`. The loop then never ends. Always build a new list.

---

[← Calculate Money in Leetcode Bank](../../01-first-steps/020-calculate-money-in-leetcode-bank/) · [All 150 questions](../../README.md) · [Build Array from Permutation →](../../02-lists/022-build-array-from-permutation/)
