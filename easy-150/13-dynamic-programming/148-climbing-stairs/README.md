# 148. Climbing Stairs

LeetCode 70 · Easy · Dynamic Programming · [Solve it on LeetCode](https://leetcode.com/problems/climbing-stairs)

## The question

You climb a staircase with `n` steps. Each time you can take 1 step or 2 steps. In how many different ways can you reach the top?

```text
Input:  n = 6
Answer: 13
```

## The idea

Think about your **last** move to step `i`. There are only two ways to get there:

- from step `i - 1` with a small move
- from step `i - 2` with a big move

So `ways(i) = ways(i - 1) + ways(i - 2)`. This is the Fibonacci row again!

Step 1 has 1 way. Step 2 has 2 ways (1+1 or 2).

## See it step by step

![Step-by-step picture: Climbing Stairs](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Step 3: come from step 2 (2 ways) or step 1 (1 way). 2 + 1 = 3
2. Step 4: come from step 3 (3 ways) or step 2 (2 ways). 3 + 2 = 5
3. Step 5: come from step 4 (5 ways) or step 3 (3 ways). 5 + 3 = 8
4. Step 6: come from step 5 (8 ways) or step 4 (5 ways). 8 + 5 = 13

Answer: 13

</details>

## The code

```python
class Solution:
    def climbStairs(self, n):
        ways = [0, 1, 2]
        for i in range(3, n + 1):
            ways.append(ways[i - 1] + ways[i - 2])
        return ways[n]
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each stair.
- Memory: **O(n)** — the list. (Two variables are enough, like in *Fibonacci Number*.)

## Common mistake

Writing down all ways by hand. It explodes fast: 45 steps already have more than one billion ways.

---

[← Fibonacci Number](../../13-dynamic-programming/147-fibonacci-number/) · [All 150 questions](../../README.md) · [Min Cost Climbing Stairs →](../../13-dynamic-programming/149-min-cost-climbing-stairs/)
