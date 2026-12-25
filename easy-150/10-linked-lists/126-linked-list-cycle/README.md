# 126. Linked List Cycle

LeetCode 141 · Easy · Linked Lists · [Solve it on LeetCode](https://leetcode.com/problems/linked-list-cycle)

## The question

Return `True` if the linked list has a **loop**: the last arrow points back to an earlier node, so you can walk forever.

```text
Input:  3 → 2 → 0 → 4, and 4 points back to 2
Answer: True
```

## The idea

Two runners again: `slow` takes 1 step and `fast` takes 2.

- No loop → `fast` reaches the end.
- Loop → both run in circles. The fast one comes closer by one step each time, so it **must** catch the slow one. Just like on a running track.

## See it step by step

![Step-by-step picture: Linked List Cycle](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Both start at the first node.
2. slow is at 2, fast is at 0. Not the same node.
3. slow is at 0, fast is at 2. Not the same node.
4. slow is at 4, fast is at 4. They meet, so there is a loop!

Answer: True

</details>

## The code

```python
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
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — the fast runner needs at most a few rounds.
- Memory: **O(1)** — two pointers.

## Common mistake

Comparing the **values** with `==`. Two different nodes can hold the same value. Use `is` to compare the nodes.

---

[← Merge Two Sorted Lists](../../10-linked-lists/125-merge-two-sorted-lists/) · [All 150 questions](../../README.md) · [Remove Duplicates from Sorted List →](../../10-linked-lists/127-remove-duplicates-from-sorted-list/)
