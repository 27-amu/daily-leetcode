"""LeetCode 1290: Convert Binary Number in a Linked List to Integer (Easy)
https://leetcode.com/problems/convert-binary-number-in-a-linked-list-to-integer
"""


# Helpers for testing. LeetCode already has the node class.

class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def linked(values):
    """Turn [1, 2, 3] into the linked list 1 -> 2 -> 3."""
    head = None
    for v in reversed(values):
        head = ListNode(v, head)
    return head


def to_list(head):
    """Turn a linked list back into a normal list."""
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out


# Copy this class to LeetCode.
class Solution:
    def getDecimalValue(self, head):
        value = 0
        now = head
        while now:
            value = value * 2 + now.val
            now = now.next
        return value


if __name__ == "__main__":
    s = Solution()
    assert s.getDecimalValue(linked([1, 0, 1])) == 5
    assert s.getDecimalValue(linked([0])) == 0
    assert s.getDecimalValue(linked([1, 1, 1, 1])) == 15
    print("All tests passed")
