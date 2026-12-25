# 75. Two Sum

LeetCode 1 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/two-sum)

## The question

Find two numbers in the list that add up to `target`. Return their **indexes**. There is always exactly one answer.

```text
Input:  nums = [3, 8, 11, 2, 7], target = 10
Answer: [1, 3]
```

## The idea

This is the most famous LeetCode question.

For each number, you know exactly which partner it needs: `need = target - nums[i]`.

So keep a dictionary of the numbers you already passed: number → index. If the partner is in it, you are done. If not, save the current number and go on.

## See it step by step

![Step-by-step picture: Two Sum](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 3 needs 10 − 3 = 7. Not seen yet. Save 3.
2. 8 needs 10 − 8 = 2. Not seen yet. Save 8.
3. 11 needs 10 − 11 = -1. Not seen yet. Save 11.
4. 2 needs 10 − 2 = 8. We saw it at index 1!

Answer: \[1, 3\]

</details>

## The code

```python
class Solution:
    def twoSum(self, nums, target):
        seen = {}
        for i in range(len(nums)):
            need = target - nums[i]
            if need in seen:
                return [seen[need], i]
            seen[nums[i]] = i
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk. Looking in a dictionary is very fast.
- Memory: **O(n)** — the dictionary.

## Common mistake

Returning the two **numbers**. The question wants their **indexes**.

---

[← Contains Duplicate](../../05-dictionaries-and-sets/074-contains-duplicate/) · [All 150 questions](../../README.md) · [Valid Anagram →](../../05-dictionaries-and-sets/076-valid-anagram/)
