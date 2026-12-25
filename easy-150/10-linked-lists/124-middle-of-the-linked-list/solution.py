"""LeetCode 876: Middle of the Linked List (Easy)
https://leetcode.com/problems/middle-of-the-linked-list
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
    def middleNode(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow


if __name__ == "__main__":
    s = Solution()
    assert s.middleNode(linked([1, 2, 3, 4, 5])).val == 3
    assert s.middleNode(linked([1, 2, 3, 4, 5, 6])).val == 4
    print("All tests passed")
