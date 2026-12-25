# 123. Reverse Linked List

LeetCode 206 · Easy · Linked Lists · [Solve it on LeetCode](https://leetcode.com/problems/reverse-linked-list)

## The question

A linked list is a chain: each node holds a value and an arrow (`next`) to the next node. Turn the whole list around and return the new first node.

```text
Input:  head = 1 → 2 → 3 → 4 → None
Answer: 4 → 3 → 2 → 1 → None
```

## The idea

You do not move any node. You only turn the **arrows** around.

Keep two pointers: `prev` (the part that is already turned) and `now` (the node you work on). For each node:

1. Save the next node, or you lose the rest of the list.
2. Turn the arrow: `now.next = prev`.
3. Move both pointers one step.

At the end `prev` is the new first node.

## See it step by step

![Step-by-step picture: Reverse Linked List](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Turn the arrow of node 1 around. It joins the finished part.
2. Turn the arrow of node 2 around. It joins the finished part.
3. Turn the arrow of node 3 around. It joins the finished part.
4. Turn the arrow of node 4 around. It joins the finished part.

Answer: 4 → 3 → 2 → 1 → None

</details>

## The code

```python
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
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — each node is visited once.
- Memory: **O(1)** — three pointers.

## Common mistake

Changing `now.next` before you save it. Then the rest of the list is gone.

---

[← Time Needed to Buy Tickets](../../09-stacks/122-time-needed-to-buy-tickets/) · [All 150 questions](../../README.md) · [Middle of the Linked List →](../../10-linked-lists/124-middle-of-the-linked-list/)
