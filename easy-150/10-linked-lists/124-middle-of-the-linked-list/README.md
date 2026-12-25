# 124. Middle of the Linked List

LeetCode 876 · Easy · Linked Lists · [Solve it on LeetCode](https://leetcode.com/problems/middle-of-the-linked-list)

## The question

Return the middle node of a linked list. If there are two middle nodes, return the **second** one.

```text
Input:  head = 1 → 2 → 3 → 4 → 5 → None
Answer: 3 → 4 → 5 → None
```

## The idea

You cannot jump to the middle of a linked list, because you do not know its length. Here is a lovely trick:

Two runners start together. `slow` takes 1 step, `fast` takes 2 steps. When `fast` reaches the end, `slow` is exactly in the middle.

## See it step by step

![Step-by-step picture: Middle of the Linked List](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Both start at the first node.
2. slow moves 1 step to 2. fast moves 2 steps to 3.
3. slow moves 1 step to 3. fast moves 2 steps to 5.

Answer: 3 → 4 → 5 → None

</details>

## The code

```python
class Solution:
    def middleNode(self, head):
        slow = head
        fast = head
        while fast and fast.next:
            slow = slow.next
            fast = fast.next.next
        return slow
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — fast walks through the list once.
- Memory: **O(1)** — two pointers.

## Common mistake

Checking only `while fast`. If `fast` is on the last node, `fast.next.next` is an error.

---

[← Reverse Linked List](../../10-linked-lists/123-reverse-linked-list/) · [All 150 questions](../../README.md) · [Merge Two Sorted Lists →](../../10-linked-lists/125-merge-two-sorted-lists/)
