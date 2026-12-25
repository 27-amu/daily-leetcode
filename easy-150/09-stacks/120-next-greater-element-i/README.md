# 120. Next Greater Element I

LeetCode 496 · Easy · Stacks · [Solve it on LeetCode](https://leetcode.com/problems/next-greater-element-i)

## The question

For each number in `nums1`, find it in `nums2`. Then look to the **right** of it and return the first number that is bigger. If there is none, use `-1`.

```text
Input:  nums1 = [4, 1, 2], nums2 = [1, 3, 4, 2]
Answer: [-1, 3, -1]
```

## The idea

The simple way:

1. Find the place of the number in `nums2`.
2. Walk to the right until you see a bigger number.

(There is a faster way with a stack. Learn this one first, then try to improve it.)

## See it step by step

![Step-by-step picture: Next Greater Element I](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Look right of 4: 2 is not bigger. Go on.
2. Nothing on the right of 4 is bigger. Write -1.
3. Look right of 1: 3 is bigger. Take it.
4. Nothing on the right of 2 is bigger. Write -1.

Answer: \[-1, 3, -1\]

</details>

## The code

```python
class Solution:
    def nextGreaterElement(self, nums1, nums2):
        answer = []
        for x in nums1:
            bigger = -1
            start = nums2.index(x)
            for j in range(start + 1, len(nums2)):
                if nums2[j] > x:
                    bigger = nums2[j]
                    break
            answer.append(bigger)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n × m)** — for each number we may walk through the whole second list.
- Memory: **O(n)** — the answer list.

## Common mistake

Taking the **biggest** number on the right. The question wants the **first** bigger one.

---

[← Backspace String Compare](../../09-stacks/119-backspace-string-compare/) · [All 150 questions](../../README.md) · [Crawler Log Folder →](../../09-stacks/121-crawler-log-folder/)
