"""LeetCode 141: Linked List Cycle (Easy)
https://leetcode.com/problems/linked-list-cycle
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


def linked_with_loop(values, back_to):
    """Make a linked list whose last node points back to index back_to."""
    head = linked(values)
    nodes = []
    node = head
    while node:
        nodes.append(node)
        node = node.next
    nodes[-1].next = nodes[back_to]
    return head


# Copy this class to LeetCode.
class Solution:
    def hasCycle(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
            if slow is fast:
                return True
        return False


if __name__ == "__main__":
    s = Solution()
    assert s.hasCycle(linked_with_loop([3, 2, 0, -4], 1)) is True
    assert s.hasCycle(linked([1, 2])) is False
    assert s.hasCycle(None) is False
    print("All tests passed")
