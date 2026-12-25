# 122. Time Needed to Buy Tickets

LeetCode 2073 · Easy · Stacks · [Solve it on LeetCode](https://leetcode.com/problems/time-needed-to-buy-tickets)

## The question

People stand in a queue. Person `i` wants `tickets[i]` tickets. Each person buys **one** ticket (1 second) and then goes to the back of the queue if they want more. Return how many seconds it takes until person `k` has all their tickets.

```text
Input:  tickets = [2, 3, 2, 5], k = 2
Answer: 7
```

## The idea

Let `need = tickets[k]`. How often does each other person buy before person `k` is done?

- People **in front** of `k` (and `k`): at most `need` times.
- People **behind** `k`: at most `need - 1` times, because we stop right when `k` buys the last ticket.

Nobody buys more than they want, so take the smaller number with `min`.

## See it step by step

![Step-by-step picture: Time Needed to Buy Tickets](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Person 0 is in front and buys 2 times. Seconds: 2
2. Person 1 is in front and buys 2 times. Seconds: 4
3. Person 2 is our person and buys 2 times. Seconds: 6
4. Person 3 is behind and buys 1 time. Seconds: 7

Answer: 7

</details>

## The code

```python
class Solution:
    def timeRequiredToBuy(self, tickets, k):
        need = tickets[k]
        seconds = 0
        for i in range(len(tickets)):
            if i <= k:
                buys = min(tickets[i], need)
            else:
                buys = min(tickets[i], need - 1)
            seconds += buys
        return seconds
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each person.
- Memory: **O(1)** — a few variables.

## Common mistake

Counting `need` rounds for the people behind `k`. The last round stops before their turn.

---

[← Crawler Log Folder](../../09-stacks/121-crawler-log-folder/) · [All 150 questions](../../README.md) · [Reverse Linked List →](../../10-linked-lists/123-reverse-linked-list/)
