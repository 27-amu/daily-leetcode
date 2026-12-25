# 91. Destination City

LeetCode 1436 · Easy · Dictionaries and Sets · [Solve it on LeetCode](https://leetcode.com/problems/destination-city)

## The question

Each path is `[from, to]`. The paths form one line without circles. Return the last city: the one with **no path going out**.

```text
Input:  paths = [["Delhi", "Agra"], ["Agra", "Jaipur"], ["Jaipur", "Mumbai"]]
Answer: "Mumbai"
```

## The idea

Every city on the way is a starting point of some path. Only the last city is not.

1. Put all starting cities in a set.
2. Look at each "to" city. The one that is not in the set is the answer.

## See it step by step

![Step-by-step picture: Destination City](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Collect all starting cities.
2. Does a path start in Agra? Yes, so it is not the end.
3. Does a path start in Jaipur? Yes, so it is not the end.
4. Does a path start in Mumbai? No! This is the last city.

Answer: "Mumbai"

</details>

## The code

```python
class Solution:
    def destCity(self, paths):
        starts = set()
        for start, end in paths:
            starts.add(start)
        for path in paths:
            if path[1] not in starts:
                return path[1]
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — two walks through the paths.
- Memory: **O(n)** — the set of starting cities.

## Common mistake

Returning the "to" city of the last path in the list. The paths are not always in order.

---

[← First Letter to Appear Twice](../../05-dictionaries-and-sets/090-first-letter-to-appear-twice/) · [All 150 questions](../../README.md) · [Reverse String →](../../06-two-pointers/092-reverse-string/)
