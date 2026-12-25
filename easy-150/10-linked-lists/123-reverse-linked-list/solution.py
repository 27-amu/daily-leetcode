"""LeetCode 206: Reverse Linked List (Easy)
https://leetcode.com/problems/reverse-linked-list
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
    def reverseList(self, head):
        prev = None
        now = head
        while now:
            after = now.next
            now.next = prev
            prev = now
            now = after
        return prev


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.reverseList(linked([1, 2, 3, 4, 5]))) == [5, 4, 3, 2, 1]
    assert s.reverseList(None) is None
    print("All tests passed")
