# 87. Find All Numbers Disappeared in an Array

LeetCode 448 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array)

## The question

The list has `n` numbers, all between 1 and `n`. Some appear twice, so some are missing. Return all missing numbers.

```text
Input:  nums = [4, 3, 2, 3, 1, 1]
Answer: [5, 6]
```

## The idea

Put all numbers in a set. Then ask for each number from 1 to `n`: "are you there?" If not, it is missing.

## See it step by step

![Step-by-step picture: Find All Numbers Disappeared in an Array](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Is 1 in the set? Yes.
2. Is 2 in the set? Yes.
3. Is 3 in the set? Yes.
4. Is 4 in the set? Yes.
5. Is 5 in the set? No, it is missing.
6. Is 6 in the set? No, it is missing.

Answer: \[5, 6\]

</details>

## The code

```python
class Solution:
    def findDisappearedNumbers(self, nums):
        present = set(nums)
        missing = []
        for x in range(1, len(nums) + 1):
            if x not in present:
                missing.append(x)
        return missing
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk to fill the set, one to check.
- Memory: **O(n)** — the set. (There is a trick with O(1) extra space, but learn this one first.)

## Common mistake

Checking from 0 to n−1. The numbers go from 1 to **n**.

---

[← Missing Number](../../05-dictionaries-and-sets/086-missing-number/) · [All 150 questions](../../README.md) · [Contains Duplicate II →](../../05-dictionaries-and-sets/088-contains-duplicate-ii/)
