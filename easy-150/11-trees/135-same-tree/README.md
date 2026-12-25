# 135. Same Tree

LeetCode 100 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/same-tree)

## The question

Return `True` if two trees have the same shape **and** the same values.

```text
Input:  p = [1, 2, 3], q = [1, 2, 4]
Answer: False
```

## The idea

Walk through both trees at the same time and compare the two nodes:

- Both empty → same.
- Only one empty → different.
- Different values → different.
- Otherwise the left sides must be the same **and** the right sides must be the same.

## See it step by step

![Step-by-step picture: Same Tree](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Compare 1 and 1. Same. Now check their children.
2. Compare 2 and 2. Same. Now check their children.
3. Compare 3 and 4. Different! The trees are not the same.

Answer: False

</details>

## The code

```python
class Solution:
    def isSameTree(self, p, q):
        if p is None and q is None:
            return True
        if p is None or q is None:
            return False
        if p.val != q.val:
            return False
        return self.isSameTree(p.left, q.left) and self.isSameTree(p.right, q.right)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each pair of nodes is compared once.
- Memory: **O(h)** — h is the height of the tree.

## Common mistake

Reading `p.val` before you check for `None`. That crashes when one tree is smaller.

---

[← Binary Tree Inorder Traversal](../../11-trees/134-binary-tree-inorder-traversal/) · [All 150 questions](../../README.md) · [Symmetric Tree →](../../11-trees/136-symmetric-tree/)
