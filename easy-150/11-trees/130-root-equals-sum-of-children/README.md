# 130. Root Equals Sum of Children

LeetCode 2236 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/root-equals-sum-of-children)

## The question

The tree has exactly three nodes: a root and two children. Return `True` if the root's value is the sum of its children.

```text
Input:  root = [10, 4, 6]
Answer: True
```

## The idea

This is your first **tree**. A tree node has three things:

- `root.val`: its value
- `root.left`: the node below on the left
- `root.right`: the node below on the right

Just read the three values and compare.

## See it step by step

![Step-by-step picture: Root Equals Sum of Children](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Add the children: 4 + 6 = 10
2. The root is 10. Equal!

Answer: True

</details>

## The code

```python
class Solution:
    def checkTree(self, root):
        children = root.left.val + root.right.val
        return root.val == children
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(1)** — always three nodes.
- Memory: **O(1)** — one number.

## Common mistake

Writing `root.left + root.right`. These are nodes, not numbers. You need `.val`.

---

[← Convert Binary Number in a Linked List to Integer](../../10-linked-lists/129-convert-binary-number-in-a-linked-list-to-integer/) · [All 150 questions](../../README.md) · [Maximum Depth of Binary Tree →](../../11-trees/131-maximum-depth-of-binary-tree/)
