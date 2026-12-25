# 88. Contains Duplicate II

LeetCode 219 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/contains-duplicate-ii)

## The question

Return `True` if the same number appears at two places that are **at most `k` steps** apart.

```text
Input:  nums = [1, 5, 9, 1, 5, 1], k = 2
Answer: True
```

## The idea

For each number we only need the **last** place where we saw it, because that is the closest one.

Dictionary: number → last index. When you see the number again, compare the two places. Then save the new place.

## See it step by step

![Step-by-step picture: Contains Duplicate II](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 1 is new. Save its place 0.
2. 5 is new. Save its place 1.
3. 9 is new. Save its place 2.
4. 1 was at 0. Distance 3 − 0 = 3. More than 2, too far. Save the new place.
5. 5 was at 1. Distance 4 − 1 = 3. More than 2, too far. Save the new place.
6. 1 was at 3. Distance 5 − 3 = 2. Close enough!

Answer: True

</details>

## The code

```python
class Solution:
    def containsNearbyDuplicate(self, nums, k):
        last = {}
        for i in range(len(nums)):
            x = nums[i]
            if x in last and i - last[x] <= k:
                return True
            last[x] = i
        return False
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(n)** — the dictionary.

## Common mistake

Keeping the **first** place instead of the last. Then the distance is too big.

---

[← Find All Numbers Disappeared in an Array](../../05-dictionaries-and-sets/087-find-all-numbers-disappeared-in-an-array/) · [All 150 questions](../../README.md) · [Longest Palindrome →](../../05-dictionaries-and-sets/089-longest-palindrome/)
