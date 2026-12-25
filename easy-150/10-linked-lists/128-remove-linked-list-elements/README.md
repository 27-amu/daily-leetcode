# 128. Remove Linked List Elements

LeetCode 203 · Easy · Linked Lists · [Solve it on LeetCode](https://leetcode.com/problems/remove-linked-list-elements)

## The question

Remove all nodes that hold the value `val`. Return the first node of the new list.

```text
Input:  head = 6 → 1 → 6 → 2 → None, val = 6
Answer: 1 → 2 → None
```

## The idea

To remove a node, the node **before** it must jump over it. But the first node has nobody before it!

The trick: put a helper node called `dummy` in front. Now every real node has a node before it, and there is no special case.

- `now.next` holds `val` → jump over it.
- Otherwise → move on.

## See it step by step

![Step-by-step picture: Remove Linked List Elements](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Put a dummy node (0) in front of the list and start there.
2. The next node is 6. Jump over it.
3. 1 is not 6. Keep it and move on.
4. The next node is 6. Jump over it.
5. 2 is not 6. Keep it and move on.

Answer: 1 → 2 → None

</details>

## The code

```python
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
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each node is visited once.
- Memory: **O(1)** — one extra node.

## Common mistake

Returning `head`. The old first node may have been removed. Return `dummy.next`.

---

[← Remove Duplicates from Sorted List](../../10-linked-lists/127-remove-duplicates-from-sorted-list/) · [All 150 questions](../../README.md) · [Convert Binary Number in a Linked List to Integer →](../../10-linked-lists/129-convert-binary-number-in-a-linked-list-to-integer/)
