"""LeetCode 203: Remove Linked List Elements (Easy)
https://leetcode.com/problems/remove-linked-list-elements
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
    def removeElements(self, head, val):
        dummy = ListNode(0, head)
        now = dummy
        while now.next:
            if now.next.val == val:
                now.next = now.next.next
            else:
                now = now.next
        return dummy.next


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.removeElements(linked([1, 2, 6, 3, 4, 5, 6]), 6)) == [1, 2, 3, 4, 5]
    assert s.removeElements(linked([7, 7, 7]), 7) is None
    print("All tests passed")
