# 127. Remove Duplicates from Sorted List

LeetCode 83 · Easy · Linked Lists · [Solve it on LeetCode](https://leetcode.com/problems/remove-duplicates-from-sorted-list)

## The question

The linked list is sorted. Remove nodes so that each value appears only once.

```text
Input:  head = 1 → 1 → 2 → 3 → 3 → None
Answer: 1 → 2 → 3 → None
```

## The idea

In a sorted list, equal values stand next to each other. So compare each node with the **next** one:

- Same value → jump over the next node: `now.next = now.next.next`. Stay where you are, because there may be a third one.
- Different value → go to the next node.

## See it step by step

![Step-by-step picture: Remove Duplicates from Sorted List](steps.svg)

<details>
<summary>The same steps as text</summary>

1. The next node is also 1. Jump over it.
2. The next node is different. Move on to 2.
3. The next node is different. Move on to 3.
4. The next node is also 3. Jump over it.

Answer: 1 → 2 → 3 → None

</details>

## The code

```python
class Solution:
    def deleteDuplicates(self, head):
        now = head
        while now and now.next:
            if now.val == now.next.val:
                now.next = now.next.next
            else:
                now = now.next
        return head
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each node is visited once.
- Memory: **O(1)** — one pointer.

## Common mistake

Moving on right after you remove a node. For `1, 1, 1` one duplicate stays in the list.

---

[← Linked List Cycle](../../10-linked-lists/126-linked-list-cycle/) · [All 150 questions](../../README.md) · [Remove Linked List Elements →](../../10-linked-lists/128-remove-linked-list-elements/)
