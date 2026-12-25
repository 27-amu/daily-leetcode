"""LeetCode 112: Path Sum (Easy)
https://leetcode.com/problems/path-sum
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
    def hasPathSum(self, root, targetSum):
        if root is None:
            return False
        rest = targetSum - root.val
        if root.left is None and root.right is None:
            return rest == 0
        return self.hasPathSum(root.left, rest) or self.hasPathSum(root.right, rest)


if __name__ == "__main__":
    s = Solution()
    assert s.hasPathSum(tree([5, 4, 8, 11, None, 13, 4, 7, 2, None, None, None, 1]), 22) is True
    assert s.hasPathSum(tree([1, 2, 3]), 5) is False
    assert s.hasPathSum(None, 0) is False
    assert s.hasPathSum(tree([1, 2]), 1) is False
    print("All tests passed")
