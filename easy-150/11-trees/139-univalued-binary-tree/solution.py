"""LeetCode 965: Univalued Binary Tree (Easy)
https://leetcode.com/problems/univalued-binary-tree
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


if __name__ == "__main__":
    s = Solution()
    assert s.isUnivalTree(tree([1, 1, 1, 1, 1, None, 1])) is True
    assert s.isUnivalTree(tree([2, 2, 2, 5, 2])) is False
    print("All tests passed")
