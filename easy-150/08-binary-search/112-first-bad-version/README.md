# 112. First Bad Version

LeetCode 278 · Easy · Binary Search · [Solve it on LeetCode](https://leetcode.com/problems/first-bad-version)

## The question

Versions 1 to `n` exist. From some version on, **all** are bad. You can ask `isBadVersion(v)`. Find the **first** bad version with as few questions as possible.

```text
Input:  n = 8 (version 6 is the first bad one)
Answer: 6
```

## The idea

The versions look like: good, good, good, **bad, bad, bad**. Find the border with binary search:

- `mid` is bad → the first bad one is `mid` or earlier. So `right = mid`. (Keep `mid`!)
- `mid` is good → the first bad one comes later. So `left = mid + 1`.

When `left` and `right` meet, that is the answer.

## See it step by step

![Step-by-step picture: First Bad Version](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Is version 4 bad? No. The first bad one comes later.
2. Is version 6 bad? Yes. The first bad one is 6 or earlier.
3. Is version 5 bad? No. The first bad one comes later.
4. left and right meet at 6. This is the first bad version.

Answer: 6

</details>

## The code

```python
class Solution:
    def firstBadVersion(self, n):
        left = 1
        right = n
        while left < right:
            mid = (left + right) // 2
            if isBadVersion(mid):
                right = mid
            else:
                left = mid + 1
        return left
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(log n)** — half of the versions go away in each step.
- Memory: **O(1)** — three variables.

## Common mistake

Writing `right = mid - 1`. If `mid` itself is the first bad version, you throw the answer away.

---

[← Search Insert Position](../../08-binary-search/111-search-insert-position/) · [All 150 questions](../../README.md) · [Guess Number Higher or Lower →](../../08-binary-search/113-guess-number-higher-or-lower/)
