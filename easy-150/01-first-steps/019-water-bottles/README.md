# 19. Water Bottles

LeetCode 1518 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/water-bottles)

## The question

You have `numBottles` full bottles. You can swap `numExchange` empty bottles for one full bottle. Drinking a full bottle makes it empty. Return the most bottles you can drink.

```text
Input:  numBottles = 9, numExchange = 3
Answer: 13
```

## The idea

Follow the story step by step:

1. Drink everything you have. All of them are now empty.
2. While you have enough empties, swap them for new full bottles.
3. Drink the new ones. They become empty too, so add them to the empties that were left over.

## See it step by step

![Step-by-step picture: Water Bottles](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Drink all 9 bottles. Now we have 9 empty ones.
2. Swap for 3 new bottles and drink. Empty now: 3 new + 0 left over = 3.
3. Swap for 1 new bottle and drink. Empty now: 1 new + 0 left over = 1.

Answer: 13

</details>

## The code

```python
class Solution:
    def numWaterBottles(self, numBottles, numExchange):
        drunk = numBottles
        empty = numBottles
        while empty >= numExchange:
            new = empty // numExchange
            left = empty % numExchange
            drunk += new
            empty = new + left
        return drunk
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(log n)** — the number of empties gets much smaller in every round.
- Memory: **O(1)** — a few counters.

## Common mistake

Throwing away the empties that were left over (`empty % numExchange`). They still count in the next round.

---

[← Three Divisors](../../01-first-steps/018-three-divisors/) · [All 150 questions](../../README.md) · [Calculate Money in Leetcode Bank →](../../01-first-steps/020-calculate-money-in-leetcode-bank/)
