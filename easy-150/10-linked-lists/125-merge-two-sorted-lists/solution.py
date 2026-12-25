"""LeetCode 21: Merge Two Sorted Lists (Easy)
https://leetcode.com/problems/merge-two-sorted-lists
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
    def mergeTwoLists(self, list1, list2):
        dummy = ListNode()
        tail = dummy
        while list1 and list2:
            if list1.val <= list2.val:
                tail.next = list1
                list1 = list1.next
            else:
                tail.next = list2
                list2 = list2.next
            tail = tail.next
        tail.next = list1 or list2
        return dummy.next


if __name__ == "__main__":
    s = Solution()
    assert to_list(s.mergeTwoLists(linked([1, 2, 4]), linked([1, 3, 4]))) == [1, 1, 2, 3, 4, 4]
    assert to_list(s.mergeTwoLists(None, linked([0]))) == [0]
    assert s.mergeTwoLists(None, None) is None
    print("All tests passed")
