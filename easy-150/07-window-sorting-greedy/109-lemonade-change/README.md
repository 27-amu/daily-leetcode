# 109. Lemonade Change

LeetCode 860 · Easy · Sliding Window, Sorting and Greedy · [Solve it on LeetCode](https://leetcode.com/problems/lemonade-change)

## The question

Lemonade costs 5. People pay with 5, 10 or 20, one after another. You start with no money and must always give the right change. Return `True` if you can.

```text
Input:  bills = [5, 5, 5, 10, 20]
Answer: True
```

## The idea

Only three cases:

- **5**: no change needed. Keep the 5.
- **10**: give back one 5.
- **20**: give back 15. Best way: one 10 and one 5. If you have no 10, give three 5s.

Why use the 10 first? A 5 is more useful, because it works as change for 10 **and** 20.

## See it step by step

![Step-by-step picture: Lemonade Change](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Someone pays 5. No change needed.
2. Someone pays 5. No change needed.
3. Someone pays 5. No change needed.
4. Someone pays 10. Give back 5.
5. Someone pays 20. Give back 15.

Answer: True

</details>

## The code

```python
class Solution:
    def lemonadeChange(self, bills):
        fives = 0
        tens = 0
        for i in range(len(bills)):
            if bills[i] == 5:
                fives += 1
            elif bills[i] == 10:
                fives -= 1
                tens += 1
            elif tens > 0:
                tens -= 1
                fives -= 1
            else:
                fives -= 3
            if fives < 0:
                return False
        return True
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each customer.
- Memory: **O(1)** — two counters.

## Common mistake

Giving three 5s when you still have a 10. Then you may miss a 5 later.

---

[← Assign Cookies](../../07-window-sorting-greedy/108-assign-cookies/) · [All 150 questions](../../README.md) · [Binary Search →](../../08-binary-search/110-binary-search/)
