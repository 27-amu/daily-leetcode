# 131. Maximum Depth of Binary Tree

LeetCode 104 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/maximum-depth-of-binary-tree)

## The question

Return how many levels the tree has: the number of nodes on the longest way from the root down.

```text
Input:  root = [3, 9, 20, None, None, 15, 7]
Answer: 3
```

## The idea

Think **recursively**: a function that calls itself for smaller parts.

Each node asks its two children: "How deep are you?" Then it takes the bigger answer and adds 1 for itself.

An empty place has depth 0. That is where the questions stop.

## See it step by step

![Step-by-step picture: Maximum Depth of Binary Tree](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Node 9: left is 0 deep, right is 0 deep. So 1 + 0 = 1
2. Node 15: left is 0 deep, right is 0 deep. So 1 + 0 = 1
3. Node 7: left is 0 deep, right is 0 deep. So 1 + 0 = 1
4. Node 20: left is 1 deep, right is 1 deep. So 1 + 1 = 2
5. Node 3: left is 1 deep, right is 2 deep. So 1 + 2 = 3

Answer: 3

</details>

## The code

```python
class Solution:
    def maxDepth(self, root):
        if root is None:
            return 0
        left = self.maxDepth(root.left)
        right = self.maxDepth(root.right)
        return 1 + max(left, right)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each node is visited once.
- Memory: **O(h)** — h is the height of the tree. The computer must remember the open calls.

## Common mistake

Forgetting the `None` case. Then the code asks an empty place for its children and crashes.

---

[← Root Equals Sum of Children](../../11-trees/130-root-equals-sum-of-children/) · [All 150 questions](../../README.md) · [Invert Binary Tree →](../../11-trees/132-invert-binary-tree/)
