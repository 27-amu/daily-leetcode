# 144. Counting Bits

LeetCode 338 · Easy · Bits · [Solve it on LeetCode](https://leetcode.com/problems/counting-bits)

## The question

For every number from 0 to `n`, count the 1s in its binary form. Return all counts in a list.

```text
Input:  n = 5
Answer: [0, 1, 1, 2, 1, 2]
```

## The idea

You could count each number on its own. But you can use answers you **already have**.

If you remove the last bit of `i`, you get `i // 2`. You solved that number before! So:

`bits[i] = bits[i // 2] + (i % 2)`

Example: 5 is `101`. Without the last bit it is `10` = 2, which has one 1. The last bit is 1, so 5 has two 1s.

## See it step by step

![Step-by-step picture: Counting Bits](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 1 is 1. Take the answer of 0 (0) and add the last bit (1): 1
2. 2 is 10. Take the answer of 1 (1) and add the last bit (0): 1
3. 3 is 11. Take the answer of 1 (1) and add the last bit (1): 2
4. 4 is 100. Take the answer of 2 (1) and add the last bit (0): 1
5. 5 is 101. Take the answer of 2 (1) and add the last bit (1): 2

Answer: \[0, 1, 1, 2, 1, 2\]

</details>

## The code

```python
class Solution:
    def countBits(self, n):
        bits = [0] * (n + 1)
        for i in range(1, n + 1):
            bits[i] = bits[i // 2] + i % 2
        return bits
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each number.
- Memory: **O(n)** — the answer list.

## Common mistake

Starting the list with n places. You need `n + 1`, because 0 and `n` are both included.

---

[← Power of Two](../../12-bits/143-power-of-two/) · [All 150 questions](../../README.md) · [Hamming Distance →](../../12-bits/145-hamming-distance/)
