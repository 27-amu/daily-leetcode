# 149. Min Cost Climbing Stairs

LeetCode 746 · Easy · Dynamic Programming · [Solve it on LeetCode](https://leetcode.com/problems/min-cost-climbing-stairs)

## The question

Step `i` costs `cost[i]`. After you pay, you can climb 1 or 2 steps. You can start on step 0 or step 1. Return the lowest price to get **past the last step**.

```text
Input:  cost = [1, 100, 1, 1, 100, 1]
Answer: 4
```

## The idea

Let `pay[i]` be the lowest price to stand on step `i` and pay for it. You came from one of the two steps before, so take the cheaper one:

`pay[i] = cost[i] + min(pay[i - 1], pay[i - 2])`

The top is one place after the last step. You can jump there from the last step or from the one before it. Take the cheaper one.

## See it step by step

![Step-by-step picture: Min Cost Climbing Stairs](steps.svg)

<details>
<summary>The same steps as text</summary>

1. You can start on step 0 (pay 1) or step 1 (pay 100).
2. Step 2: 1 + the cheaper of 1 and 100 = 2
3. Step 3: 1 + the cheaper of 100 and 2 = 3
4. Step 4: 100 + the cheaper of 2 and 3 = 102
5. Step 5: 1 + the cheaper of 3 and 102 = 4
6. Jump to the top from one of the last two steps. The cheaper one costs 4.

Answer: 4

</details>

## The code

```python
class Solution:
    def minCostClimbingStairs(self, cost):
        pay = [cost[0], cost[1]]
        for i in range(2, len(cost)):
            pay.append(cost[i] + min(pay[i - 1], pay[i - 2]))
        return min(pay[-1], pay[-2])
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each stair.
- Memory: **O(n)** — the list. (Two variables are enough here too.)

## Common mistake

Thinking the last step is the top. The top is one place **after** it.

---

[← Climbing Stairs](../../13-dynamic-programming/148-climbing-stairs/) · [All 150 questions](../../README.md) · [Pascal's Triangle →](../../13-dynamic-programming/150-pascals-triangle/)
