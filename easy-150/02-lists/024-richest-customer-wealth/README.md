# 24. Richest Customer Wealth

LeetCode 1672 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/richest-customer-wealth)

## The question

`accounts` is a table. Each row is one customer, and the numbers are the money in each of their banks. Return how much money the **richest** customer has.

```text
Input:  accounts = [[1, 5], [7, 3], [3, 5]]
Answer: 10
```

## The idea

Two jobs in one loop:

1. Add up one row. That is the wealth of one customer.
2. If it is bigger than the best so far, remember it.

This "remember the best so far" pattern is used in very many problems.

## See it step by step

![Step-by-step picture: Richest Customer Wealth](steps.svg)

<details>
<summary>The same steps as text</summary>

1. This customer has 6. That is a new best!
2. This customer has 10. That is a new best!
3. This customer has 8. Not more than 10, so nothing changes.

Answer: 10

</details>

## The code

```python
class Solution:
    def maximumWealth(self, accounts):
        best = 0
        for customer in accounts:
            wealth = sum(customer)
            if wealth > best:
                best = wealth
        return best
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(m × n)** — we look at every number in the table once.
- Memory: **O(1)** — two variables.

## Common mistake

Returning the row number instead of the amount of money.

---

[← Running Sum of 1d Array](../../02-lists/023-running-sum-of-1d-array/) · [All 150 questions](../../README.md) · [Kids With the Greatest Number of Candies →](../../02-lists/025-kids-with-the-greatest-number-of-candies/)
