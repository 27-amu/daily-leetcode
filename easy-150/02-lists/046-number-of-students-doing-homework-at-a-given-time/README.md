# 46. Number of Students Doing Homework at a Given Time

LeetCode 1450 · Easy · Lists · [Solve it on LeetCode](https://leetcode.com/problems/number-of-students-doing-homework-at-a-given-time)

## The question

Student `i` starts homework at `startTime[i]` and finishes at `endTime[i]`. Count how many students are working at the moment `queryTime`.

```text
Input:  startTime = [1, 2, 3], endTime = [3, 2, 7], queryTime = 4
Answer: 1
```

## The idea

A student is working if they have already started **and** have not finished yet:

`start <= queryTime <= end`

Python lets you write it exactly like in maths. Check each student and count.

## See it step by step

![Step-by-step picture: Number of Students Doing Homework at a Given Time](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Student 0 works from 1 to 3. Is 4 inside? No.
2. Student 1 works from 2 to 2. Is 4 inside? No.
3. Student 2 works from 3 to 7. Is 4 inside? Yes.

Answer: 1

</details>

## The code

```python
class Solution:
    def busyStudent(self, startTime, endTime, queryTime):
        count = 0
        for i in range(len(startTime)):
            if startTime[i] <= queryTime <= endTime[i]:
                count += 1
        return count
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one check for each student.
- Memory: **O(1)** — one counter.

## Common mistake

Using `<` instead of `<=`. A student who starts or ends exactly at `queryTime` also counts.

---

[← Transform Array by Parity](../../02-lists/045-transform-array-by-parity/) · [All 150 questions](../../README.md) · [Count Pairs Whose Sum is Less than Target →](../../02-lists/047-count-pairs-whose-sum-is-less-than-target/)
