# 134. Binary Tree Inorder Traversal

LeetCode 94 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/binary-tree-inorder-traversal)

## The question

Visit all nodes in *inorder*: first the left side, then the node itself, then the right side. Return the values in that order.

```text
Input:  root = [4, 2, 5, 1, 3]
Answer: [1, 2, 3, 4, 5]
```

## The idea

"In" means **in the middle**: you write down the node between its left and right side.

So go left as far as you can before you write anything down.

**Good to know:** in a *binary search tree*, inorder gives you the values in sorted order. Look at the picture!

## See it step by step

![Step-by-step picture: Binary Tree Inorder Traversal](steps.svg)

<details>
<summary>The same steps as text</summary>

1. The left side of 1 is done. Write down 1. Then go right.
2. The left side of 2 is done. Write down 2. Then go right.
3. The left side of 3 is done. Write down 3. Then go right.
4. The left side of 4 is done. Write down 4. Then go right.
5. The left side of 5 is done. Write down 5. Then go right.

Answer: \[1, 2, 3, 4, 5\]

</details>

## The code

```python
class Solution:
    def inorderTraversal(self, root):
        answer = []

        def visit(node):
            if node is None:
                return
            visit(node.left)
            answer.append(node.val)
            visit(node.right)

        visit(root)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each node is visited once.
- Memory: **O(h)** — h is the height of the tree.

## Common mistake

Mixing up the three orders. The name tells you where **the node itself** comes: pre = first, in = middle, post = last.

---

[← Binary Tree Preorder Traversal](../../11-trees/133-binary-tree-preorder-traversal/) · [All 150 questions](../../README.md) · [Same Tree →](../../11-trees/135-same-tree/)
