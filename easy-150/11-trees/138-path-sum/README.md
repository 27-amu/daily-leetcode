# 138. Path Sum

LeetCode 112 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/path-sum)

## The question

A *leaf* is a node without children. Is there a way from the root down to a leaf where the values add up to `targetSum`?

```text
Input:  root = [5, 4, 8, 7, 2, None, 1], targetSum = 11
Answer: True
```

## The idea

Subtract each value from the target on your way down. `rest` tells you how much is still missing.

At a leaf, look at `rest`. If it is 0, you found a path. If not, go back and try another way.

## See it step by step

![Step-by-step picture: Path Sum](steps.svg)

<details>
<summary>The same steps as text</summary>

1. At 5: 11 − 5 = 6 still missing.
2. At 4: 6 − 4 = 2 still missing.
3. At 7: 2 − 7 = -5 still missing. A leaf, but not 0. Go back.
4. At 2: 2 − 2 = 0 still missing. A leaf and nothing is missing. Found!

Answer: True

</details>

## The code

```python
class Solution:
    def hasPathSum(self, root, targetSum):
        if root is None:
            return False
        rest = targetSum - root.val
        if root.left is None and root.right is None:
            return rest == 0
        return self.hasPathSum(root.left, rest) or self.hasPathSum(root.right, rest)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — in the worst case we visit every node.
- Memory: **O(h)** — h is the height of the tree.

## Common mistake

Stopping at a node that is **not** a leaf. The path must go all the way down.

---

[← Search in a Binary Search Tree](../../11-trees/137-search-in-a-binary-search-tree/) · [All 150 questions](../../README.md) · [Univalued Binary Tree →](../../11-trees/139-univalued-binary-tree/)
