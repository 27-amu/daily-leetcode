# 137. Search in a Binary Search Tree

LeetCode 700 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/search-in-a-binary-search-tree)

## The question

In a *binary search tree* all smaller values are on the left of a node and all bigger values on the right. Find the node with the value `val` and return it. If it is not there, return `None`.

```text
Input:  root = [8, 3, 10, 1, 6, None, 14], val = 6
Answer: the node with the value 6
```

## The idea

It works like binary search. At each node you know which way to go:

- `val` is equal → found
- `val` is smaller → go left
- `val` is bigger → go right

You never have to look at the other side.

## See it step by step

![Step-by-step picture: Search in a Binary Search Tree](steps.svg)

<details>
<summary>The same steps as text</summary>

1. We look for 6. Here is 8. Too big, go left.
2. We look for 6. Here is 3. Too small, go right.
3. We look for 6. Here is 6. Found it!

Answer: the node with the value 6

</details>

## The code

```python
class Solution:
    def searchBST(self, root, val):
        node = root
        while node:
            if node.val == val:
                return node
            if val < node.val:
                node = node.left
            else:
                node = node.right
        return None
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(h)** — h is the height. We only walk down one way.
- Memory: **O(1)** — one pointer.

## Common mistake

Searching both sides like in a normal tree. It works, but you do not use the order at all.

---

[← Symmetric Tree](../../11-trees/136-symmetric-tree/) · [All 150 questions](../../README.md) · [Path Sum →](../../11-trees/138-path-sum/)
