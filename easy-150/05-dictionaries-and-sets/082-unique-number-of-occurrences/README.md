# 82. Unique Number of Occurrences

LeetCode 1207 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/unique-number-of-occurrences)

## The question

Count how often each number appears. Return `True` if all these counts are **different** from each other.

```text
Input:  arr = [1, 2, 2, 1, 1, 3]
Answer: True
```

## The idea

1. Count each number with a dictionary.
2. Look only at the counts. Put them in a set. A set removes duplicates.
3. If the set has the same size as the list of counts, nothing was removed. So all counts are different.

## See it step by step

![Step-by-step picture: Unique Number of Occurrences](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Count each number.
2. Take only the counts.
3. As a set: 3 different values for 3 counts. All are different.

Answer: True

</details>

## The code

```python
class Solution:
    def uniqueOccurrences(self, arr):
        count = {}
        for x in arr:
            count[x] = count.get(x, 0) + 1
        counts = list(count.values())
        return len(counts) == len(set(counts))
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk to count, one to check.
- Memory: **O(n)** — the dictionary and the set.

## Common mistake

Checking if the **numbers** are unique. The question is about how often they appear.

---

[← Majority Element](../../05-dictionaries-and-sets/081-majority-element/) · [All 150 questions](../../README.md) · [Check if the Sentence Is Pangram →](../../05-dictionaries-and-sets/083-check-if-the-sentence-is-pangram/)
