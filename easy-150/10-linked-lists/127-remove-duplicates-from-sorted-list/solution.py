"""LeetCode 83: Remove Duplicates from Sorted List (Easy)
https://leetcode.com/problems/remove-duplicates-from-sorted-list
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
    def deleteDuplicates(self, head):
        now = head
        while now and now.next:
            if now.val == now.next.val:
                now.next = now.next.next
            else:
                now = now.next
        return head


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.deleteDuplicates(linked([1, 1, 2]))) == [1, 2]
    assert to_list(s.deleteDuplicates(linked([1, 1, 1]))) == [1]
    assert s.deleteDuplicates(None) is None
    print("All tests passed")
