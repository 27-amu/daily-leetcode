# 84. Sum of Unique Elements

LeetCode 1748 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/sum-of-unique-elements)

## The question

Add up all numbers that appear **exactly once** in the list.

```text
Input:  nums = [1, 2, 3, 2]
Answer: 4
```

## The idea

1. Count each number with a dictionary.
2. Go through the dictionary and add the numbers that have count 1.

## See it step by step

![Step-by-step picture: Sum of Unique Elements](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Count each number.
2. 1 appears 1 time. Add it. Total: 1
3. 2 appears 2 times. Skip it.
4. 3 appears 1 time. Add it. Total: 4

Answer: 4

</details>

## The code

```python
class Solution:
    def sumOfUnique(self, nums):
        count = {}
        for x in nums:
            count[x] = count.get(x, 0) + 1
        total = 0
        for x in count:
            if count[x] == 1:
                total += x
        return total
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one walk to count, one to add.
- Memory: **O(n)** — the dictionary.

## Common mistake

Adding every different number once. Here 2 appears two times, so it must **not** be added at all.

---

[← Check if the Sentence Is Pangram](../../05-dictionaries-and-sets/083-check-if-the-sentence-is-pangram/) · [All 150 questions](../../README.md) · [Isomorphic Strings →](../../05-dictionaries-and-sets/085-isomorphic-strings/)
