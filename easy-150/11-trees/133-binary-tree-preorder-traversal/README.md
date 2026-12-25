# 133. Binary Tree Preorder Traversal

LeetCode 144 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/binary-tree-preorder-traversal)

## The question

Visit all nodes in *preorder*: first the node itself, then its left side, then its right side. Return the values in that order.

```text
Input:  root = [1, 2, 5, 3, 4]
Answer: [1, 2, 3, 4, 5]
```

## The idea

"Pre" means **before**: you write down the node before you go to its children.

A small helper function `visit` does three things:

1. Write down the value.
2. Visit the left side.
3. Visit the right side.

## See it step by step

![Step-by-step picture: Binary Tree Preorder Traversal](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Write down 1. Then go left, then right.
2. Write down 2. Then go left, then right.
3. Write down 3. Then go left, then right.
4. Write down 4. Then go left, then right.
5. Write down 5. Then go left, then right.

Answer: \[1, 2, 3, 4, 5\]

</details>

## The code

```python
class Solution:
    def preorderTraversal(self, root):
        answer = []

        def visit(node):
            if node is None:
                return
            answer.append(node.val)
            visit(node.left)
            visit(node.right)

        visit(root)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each node is visited once.
- Memory: **O(h)** — h is the height of the tree.

## Common mistake

Writing the value down after visiting the left side. That is **inorder**, a different order.

---

[← Invert Binary Tree](../../11-trees/132-invert-binary-tree/) · [All 150 questions](../../README.md) · [Binary Tree Inorder Traversal →](../../11-trees/134-binary-tree-inorder-traversal/)
