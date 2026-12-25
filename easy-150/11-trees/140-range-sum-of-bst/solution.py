"""LeetCode 938: Range Sum of BST (Easy)
https://leetcode.com/problems/range-sum-of-bst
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


if __name__ == "__main__":
    s = Solution()
    assert s.rangeSumBST(tree([10, 5, 15, 3, 7, None, 18]), 7, 15) == 32
    assert s.rangeSumBST(tree([10, 5, 15, 3, 7, 13, 18, 1, None, 6]), 6, 10) == 23
    print("All tests passed")
