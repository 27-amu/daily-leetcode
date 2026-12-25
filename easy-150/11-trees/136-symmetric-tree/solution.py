"""LeetCode 101: Symmetric Tree (Easy)
https://leetcode.com/problems/symmetric-tree
"""


# Helpers for testing. LeetCode already has the node class.

class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right


def tree(values):
    """Build a tree from a level-by-level list. None means "no node here"."""
    if not values:
        return None
    nodes = [None if v is None else TreeNode(v) for v in values]
    children = nodes[1:]
    for node in nodes:
        if node is not None:
            if children:
                node.left = children.pop(0)
            if children:
                node.right = children.pop(0)
    return nodes[0]


def to_levels(root):
    """Turn a tree back into a level-by-level list."""
    out, line = [], [root]
    while line:
        node = line.pop(0)
        out.append(node.val if node else None)
        if node:
            line += [node.left, node.right]
    while out and out[-1] is None:
        out.pop()
    return out


# Copy this class to LeetCode.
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


if __name__ == "__main__":
    s = Solution()
    assert s.isSymmetric(tree([1, 2, 2, 3, 4, 4, 3])) is True
    assert s.isSymmetric(tree([1, 2, 2, None, 3, None, 3])) is False
    print("All tests passed")
