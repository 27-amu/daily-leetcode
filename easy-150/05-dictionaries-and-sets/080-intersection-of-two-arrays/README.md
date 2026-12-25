# 80. Intersection of Two Arrays

LeetCode 349 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/intersection-of-two-arrays)

## The question

Return the numbers that appear in **both** lists. Each number should be in the answer only once. Any order is fine.

```text
Input:  nums1 = [4, 9, 5], nums2 = [9, 4, 9, 8]
Answer: [4, 9]
```

## The idea

1. Put all numbers of the first list into a set.
2. Go through the second list. If a number is in the set, add it to the answer.
3. The answer is a set too, so nothing appears twice.

## See it step by step

![Step-by-step picture: Intersection of Two Arrays](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Is 9 in the first set? Yes, keep it.
2. Is 4 in the first set? Yes, keep it.
3. Is 9 in the first set? Yes, keep it.
4. Is 8 in the first set? No.

Answer: \[4, 9\]

</details>

## The code

```python
class Solution:
    def intersection(self, nums1, nums2):
        first = set(nums1)
        common = set()
        for i in range(len(nums2)):
            if nums2[i] in first:
                common.add(nums2[i])
        return list(common)
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n + m)** — each list is read once.
- Memory: **O(n)** — the sets.

## Common mistake

Using a list for the answer without checking. Then 9 appears two times.

---

[← Find the Difference](../../05-dictionaries-and-sets/079-find-the-difference/) · [All 150 questions](../../README.md) · [Majority Element →](../../05-dictionaries-and-sets/081-majority-element/)
