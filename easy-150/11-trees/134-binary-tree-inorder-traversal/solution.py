"""LeetCode 94: Binary Tree Inorder Traversal (Easy)
https://leetcode.com/problems/binary-tree-inorder-traversal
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


if __name__ == "__main__":
    s = Solution()
    assert s.inorderTraversal(tree([1, None, 2, 3])) == [1, 3, 2]
    assert s.inorderTraversal(tree([4, 2, 5, 1, 3])) == [1, 2, 3, 4, 5]
    assert s.inorderTraversal(None) == []
    print("All tests passed")
