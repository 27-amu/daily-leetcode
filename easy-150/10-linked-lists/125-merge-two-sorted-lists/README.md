# 125. Merge Two Sorted Lists

LeetCode 21 · Easy · Linked Lists · [Solve it on LeetCode](https://leetcode.com/problems/merge-two-sorted-lists)

## The question

You get two sorted linked lists. Join them into one sorted list and return its first node.

```text
Input:  list1 = 1 → 3 → 6 → None, list2 = 2 → 3 → None
Answer: 1 → 2 → 3 → 3 → 6 → None
```

## The idea

Imagine two sorted piles of cards, face up. Always take the **smaller** of the two top cards and put it at the end of your new pile. When one pile is empty, put the rest of the other pile behind it.

A helper node called `dummy` stands in front of the new list. So you never need a special case for the first node.

## See it step by step

![Step-by-step picture: Merge Two Sorted Lists](steps.svg)

<details>
<summary>The same steps as text</summary>

1. The smaller first node is 1. Take it.
2. The smaller first node is 2. Take it.
3. The smaller first node is 3. Take it.
4. The smaller first node is 3. Take it.
5. One list is empty. Add the rest of the other one.

Answer: 1 → 2 → 3 → 3 → 6 → None

</details>

## The code

```python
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
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n + m)** — each node is taken once.
- Memory: **O(1)** — we use the old nodes again.

## Common mistake

Forgetting the last line. Without it, the rest of the longer list is lost.

---

[← Middle of the Linked List](../../10-linked-lists/124-middle-of-the-linked-list/) · [All 150 questions](../../README.md) · [Linked List Cycle →](../../10-linked-lists/126-linked-list-cycle/)
