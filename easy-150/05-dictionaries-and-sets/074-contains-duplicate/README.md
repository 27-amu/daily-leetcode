# 74. Contains Duplicate

LeetCode 217 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/contains-duplicate)

## The question

Return `True` if any number appears **two or more times** in the list.

```text
Input:  nums = [4, 7, 2, 7]
Answer: True
```

## The idea

Walk through the list and put every number into a **set** called `seen`.

Before you put a number in, ask: is it already there? If yes, you found a duplicate. Checking a set is very fast, so this is much better than comparing all pairs.

## See it step by step

![Step-by-step picture: Contains Duplicate](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Is 4 in the set? No. Put it in.
2. Is 7 in the set? No. Put it in.
3. Is 2 in the set? No. Put it in.
4. Is 7 in the set? Yes! A duplicate.

Answer: True

</details>

## The code

```python
class Solution:
    def containsDuplicate(self, nums):
        seen = set()
        for i in range(len(nums)):
            if nums[i] in seen:
                return True
            seen.add(nums[i])
        return False
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(n)** — the set can hold all numbers.

## Common mistake

Adding the number **before** you check. Then it always finds itself.

---

[← Remove Trailing Zeros From a String](../../04-strings/073-remove-trailing-zeros-from-a-string/) · [All 150 questions](../../README.md) · [Two Sum →](../../05-dictionaries-and-sets/075-two-sum/)
