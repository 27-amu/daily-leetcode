# 136. Symmetric Tree

LeetCode 101 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/symmetric-tree)

## The question

Return `True` if the tree is a mirror of itself: the left side looks like the right side in a mirror.

```text
Input:  root = [1, 2, 2, 3, 4, 4, 3]
Answer: True
```

## The idea

This is *Same Tree* with a small twist. In a mirror, left and right change places. So for two nodes `a` and `b`:

- their values must be the same
- the **left** child of `a` must mirror the **right** child of `b` (outside)
- the **right** child of `a` must mirror the **left** child of `b` (inside)

## See it step by step

![Step-by-step picture: Symmetric Tree](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Compare 2 and 2. Same.
2. Compare 3 and 3. Same.
3. Compare 4 and 4. Same.

Answer: True

</details>

## The code

```python
class Solution:
    def isSymmetric(self, root):
        def mirror(a, b):
            if a is None and b is None:
                return True
            if a is None or b is None:
                return False
            if a.val != b.val:
                return False
            return mirror(a.left, b.right) and mirror(a.right, b.left)

        return mirror(root.left, root.right)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each node is compared once.
- Memory: **O(h)** — h is the height of the tree.

## Common mistake

Comparing left with left. In a mirror, left belongs to right.

---

[← Same Tree](../../11-trees/135-same-tree/) · [All 150 questions](../../README.md) · [Search in a Binary Search Tree →](../../11-trees/137-search-in-a-binary-search-tree/)
