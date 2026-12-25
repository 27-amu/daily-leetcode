# 140. Range Sum of BST

LeetCode 938 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/range-sum-of-bst)

## The question

In a binary search tree, add up all values between `low` and `high` (both included).

```text
Input:  root = [10, 5, 15, 3, 7, None, 18], low = 7, high = 15
Answer: 32
```

## The idea

You could visit all nodes. But the order of a search tree lets you skip whole sides:

- The value is **smaller** than `low` → everything on its left is even smaller. Look only right.
- The value is **bigger** than `high` → everything on its right is even bigger. Look only left.
- The value is inside → add it and look at both sides.

## See it step by step

![Step-by-step picture: Range Sum of BST](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 10 is between 7 and 15. Add it. Look at both sides.
2. 5 is smaller than 7. Skip it and its left side.
3. 7 is between 7 and 15. Add it. Look at both sides.
4. 15 is between 7 and 15. Add it. Look at both sides.
5. 18 is bigger than 15. Skip it and its right side.

Answer: 32

</details>

## The code

```python
class Solution:
    def rangeSumBST(self, root, low, high):
        if root is None:
            return 0
        if root.val < low:
            return self.rangeSumBST(root.right, low, high)
        if root.val > high:
            return self.rangeSumBST(root.left, low, high)
        left = self.rangeSumBST(root.left, low, high)
        right = self.rangeSumBST(root.right, low, high)
        return root.val + left + right
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — in the worst case all nodes are in the range.
- Memory: **O(h)** — h is the height of the tree.

## Common mistake

Returning 0 when a node is outside the range. One of its sides can still have good values.

---

[← Univalued Binary Tree](../../11-trees/139-univalued-binary-tree/) · [All 150 questions](../../README.md) · [Single Number →](../../12-bits/141-single-number/)
