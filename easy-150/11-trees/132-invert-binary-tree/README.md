# 132. Invert Binary Tree

LeetCode 226 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/invert-binary-tree)

## The question

Turn the tree into its mirror image: left becomes right everywhere.

```text
Input:  root = [4, 2, 7, 1, 3, 6, 9]
Answer: [4, 7, 2, 9, 6, 3, 1]
```

## The idea

At each node, swap the left and the right side. Then do the same for both children. After every node has swapped, the whole tree is mirrored.

## See it step by step

![Step-by-step picture: Invert Binary Tree](steps.svg)

<details>
<summary>The same steps as text</summary>

1. This is the tree at the start.
2. Swap the two sides of node 4.
3. Swap the two sides of node 7.
4. Swap the two sides of node 2.

Answer: \[4, 7, 2, 9, 6, 3, 1\]

</details>

## The code

```python
class Solution:
    def invertTree(self, root):
        if root is None:
            return None
        root.left, root.right = root.right, root.left
        self.invertTree(root.left)
        self.invertTree(root.right)
        return root
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each node is visited once.
- Memory: **O(h)** — h is the height of the tree.

## Common mistake

Swapping in two lines without a helper: `root.left = root.right` already destroys the old left side.

---

[← Maximum Depth of Binary Tree](../../11-trees/131-maximum-depth-of-binary-tree/) · [All 150 questions](../../README.md) · [Binary Tree Preorder Traversal →](../../11-trees/133-binary-tree-preorder-traversal/)
