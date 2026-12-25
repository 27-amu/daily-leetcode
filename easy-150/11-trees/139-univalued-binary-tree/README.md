# 139. Univalued Binary Tree

LeetCode 965 · Easy · Trees · [Solve it on LeetCode](https://leetcode.com/problems/univalued-binary-tree)

## The question

Return `True` if **all** nodes in the tree have the same value.

```text
Input:  root = [2, 2, 2, 5, 2]
Answer: False
```

## The idea

Visit every node and compare it with the root. This time we do it without recursion: a list called `todo` holds the nodes we still have to visit.

1. Take a node out of the list.
2. Different value? Return `False`.
3. Put its children into the list.

## See it step by step

![Step-by-step picture: Univalued Binary Tree](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Compare 2 with the root's 2. Same.
2. Compare 2 with the root's 2. Same.
3. Compare 2 with the root's 2. Same.
4. Compare 2 with the root's 2. Same.
5. Compare 5 with the root's 2. Different!

Answer: False

</details>

## The code

```python
class Solution:
    def isUnivalTree(self, root):
        todo = [root]
        while todo:
            node = todo.pop()
            if node.val != root.val:
                return False
            if node.left:
                todo.append(node.left)
            if node.right:
                todo.append(node.right)
        return True
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each node is visited once.
- Memory: **O(n)** — the todo list.

## Common mistake

Putting `None` into the list. Then `node.val` crashes. Check that the child exists first.

---

[← Path Sum](../../11-trees/138-path-sum/) · [All 150 questions](../../README.md) · [Range Sum of BST →](../../11-trees/140-range-sum-of-bst/)
