# 104. Best Time to Buy and Sell Stock

LeetCode 121 · Easy · Sliding Window, Sorting and Greedy · [Solve it on LeetCode](https://leetcode.com/problems/best-time-to-buy-and-sell-stock)

## The question

`prices[i]` is the price of a stock on day `i`. Buy on one day and sell on a **later** day. Return the biggest profit. If you cannot make a profit, return 0.

```text
Input:  prices = [7, 1, 5, 3, 6, 4]
Answer: 5
```

## The idea

Walk through the days and ask each day: "If I sell **today**, what is my best profit?"

You would have bought on the cheapest day before today. So you only need to remember two things:

- `cheapest`: the lowest price so far
- `best`: the biggest profit so far

## See it step by step

![Step-by-step picture: Best Time to Buy and Sell Stock](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Price 1 is a new lowest price. Remember it.
2. Sell at 5? Profit 5 − 1 = 4. Best: 4
3. Sell at 3? Profit 3 − 1 = 2. Best: 4
4. Sell at 6? Profit 6 − 1 = 5. Best: 5
5. Sell at 4? Profit 4 − 1 = 3. Best: 5

Answer: 5

</details>

## The code

```python
class Solution:
    def maxProfit(self, prices):
        cheapest = prices[0]
        best = 0
        for i in range(1, len(prices)):
            if prices[i] < cheapest:
                cheapest = prices[i]
            else:
                best = max(best, prices[i] - cheapest)
        return best
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the days.
- Memory: **O(1)** — two variables.

## Common mistake

Taking the highest minus the lowest price. The highest day may come **before** the lowest day.

---

[← Maximum Average Subarray I](../../07-window-sorting-greedy/103-maximum-average-subarray-i/) · [All 150 questions](../../README.md) · [Height Checker →](../../07-window-sorting-greedy/105-height-checker/)
