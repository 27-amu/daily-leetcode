# 25. Kids With the Greatest Number of Candies

LeetCode 1431 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/kids-with-the-greatest-number-of-candies)

## The question

`candies[i]` is how many candies kid `i` has. You have some extra candies. For each kid ask: "If I give **all** the extra candies to this kid, will they have the most (or be equal to the most)?" Return a list of `True` and `False`.

```text
Input:  candies = [2, 5, 1, 4], extraCandies = 3
Answer: [True, True, False, True]
```

## The idea

1. Find the biggest pile first. You only need to do this once.
2. For each kid, check `candies + extra >= biggest`.

## See it step by step

![Step-by-step picture: Kids With the Greatest Number of Candies](steps.svg)

<details>
<summary>The same steps as text</summary>

1. The biggest pile right now is 5.
2. 2 + 3 = 5. Is it at least 5? Yes.
3. 5 + 3 = 8. Is it at least 5? Yes.
4. 1 + 3 = 4. Is it at least 5? No.
5. 4 + 3 = 7. Is it at least 5? Yes.

Answer: \[True, True, False, True\]

</details>

## The code

```python
class Solution:
    def kidsWithCandies(self, candies, extraCandies):
        most = max(candies)
        answer = []
        for i in range(len(candies)):
            answer.append(candies[i] + extraCandies >= most)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk to find the biggest, one walk to compare.
- Memory: **O(n)** — the answer list.

## Common mistake

Using `>` instead of `>=`. A kid who is **equal** to the most also counts.

---

[← Richest Customer Wealth](../../02-lists/024-richest-customer-wealth/) · [All 150 questions](../../README.md) · [Shuffle the Array →](../../02-lists/026-shuffle-the-array/)
