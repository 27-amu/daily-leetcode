# 121. Crawler Log Folder

LeetCode 1598 · Easy · Stacks · [Solve it on LeetCode](https://leetcode.com/problems/crawler-log-folder)

## The question

You start in the main folder. `"../"` goes one folder up (in the main folder it does nothing). `"./"` stays. `"x/"` goes into folder x. Return how many steps up you need to get back to the main folder.

```text
Input:  logs = ["d1/", "d2/", "../", "d21/", "./"]
Answer: 2
```

## The idea

You do not need the folder names. You only need to know **how deep** you are:

- `"../"` → depth − 1, but never less than 0
- `"./"` → nothing
- anything else → depth + 1

## See it step by step

![Step-by-step picture: Crawler Log Folder](steps.svg)

<details>
<summary>The same steps as text</summary>

1. "d1/": go into the folder. Depth: 1
2. "d2/": go into the folder. Depth: 2
3. "../": go up. Depth: 1
4. "d21/": go into the folder. Depth: 2
5. "./": stay here. Depth: 2

Answer: 2

</details>

## The code

```python
class Solution:
    def minOperations(self, logs):
        depth = 0
        for i in range(len(logs)):
            if logs[i] == "../":
                depth = max(0, depth - 1)
            elif logs[i] != "./":
                depth += 1
        return depth
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for each log.
- Memory: **O(1)** — one counter.

## Common mistake

Letting the depth become negative when you are already in the main folder.

---

[← Next Greater Element I](../../09-stacks/120-next-greater-element-i/) · [All 150 questions](../../README.md) · [Time Needed to Buy Tickets →](../../09-stacks/122-time-needed-to-buy-tickets/)
