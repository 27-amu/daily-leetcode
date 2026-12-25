# 81. Majority Element

LeetCode 169 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/majority-element)

## The question

One number appears in **more than half** of the list. Return it.

```text
Input:  nums = [2, 2, 1, 1, 1, 2, 2]
Answer: 2
```

## The idea

You can count with a dictionary. But there is a beautiful trick that needs no extra memory (the *Boyer-Moore vote*):

- Keep one `candidate` and its `votes`.
- Same number → one vote more.
- Different number → one vote less.
- No votes left → the next number becomes the candidate.

The majority number has more votes than all others together, so it always wins.

## See it step by step

![Step-by-step picture: Majority Element](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 2 is the candidate: one vote more. Votes: 1
2. 2 is the candidate: one vote more. Votes: 2
3. 1 is different: one vote less. Votes: 1
4. 1 is different: one vote less. Votes: 0
5. 1 is the candidate: one vote more. Votes: 1
6. 2 is different: one vote less. Votes: 0
7. 2 is the candidate: one vote more. Votes: 1

Answer: 2

</details>

## The code

```python
class Solution:
    def majorityElement(self, nums):
        candidate = None
        votes = 0
        for i in range(len(nums)):
            if votes == 0:
                candidate = nums[i]
            if nums[i] == candidate:
                votes += 1
            else:
                votes -= 1
        return candidate
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk through the list.
- Memory: **O(1)** — two variables.

## Common mistake

Changing the candidate when votes become 0 at once. Change it only when the **next** number comes.

---

[← Intersection of Two Arrays](../../05-dictionaries-and-sets/080-intersection-of-two-arrays/) · [All 150 questions](../../README.md) · [Unique Number of Occurrences →](../../05-dictionaries-and-sets/082-unique-number-of-occurrences/)
