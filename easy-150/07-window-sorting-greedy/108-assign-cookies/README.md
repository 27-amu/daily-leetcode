# 108. Assign Cookies

LeetCode 455 · Easy · Sliding Window, Sorting and Greedy · [Solve it on LeetCode](https://leetcode.com/problems/assign-cookies)

## The question

Child `i` is happy if the cookie has at least size `g[i]`. Each child gets at most one cookie. The cookie sizes are in `s`. Return how many children you can make happy.

```text
Input:  g = [1, 2, 4], s = [1, 1, 3]
Answer: 2
```

## The idea

Do not waste big cookies on children who are happy with small ones. This is a **greedy** idea.

1. Sort the children and the cookies.
2. Start with the child who needs the least.
3. Go through the cookies from small to big. If the cookie is big enough, give it away and go to the next child. If not, nobody can use it.

## See it step by step

![Step-by-step picture: Assign Cookies](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Cookie 1 is enough for this child (needs 1). Happy children: 1
2. Cookie 1 is too small for this child (needs 2). Nobody can use it.
3. Cookie 3 is enough for this child (needs 2). Happy children: 2

Answer: 2

</details>

## The code

```python
class Solution:
    def findContentChildren(self, g, s):
        g.sort()
        s.sort()
        child = 0
        for cookie in range(len(s)):
            if child < len(g) and s[cookie] >= g[child]:
                child += 1
        return child
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n log n + m log m)** — sorting both lists.
- Memory: **O(1)** — two indexes. (Python uses a little extra memory inside `sort`.)

## Common mistake

Not sorting. Then a big cookie may go to a child with a small need.

---

[← Can Make Arithmetic Progression From Sequence](../../07-window-sorting-greedy/107-can-make-arithmetic-progression-from-sequence/) · [All 150 questions](../../README.md) · [Lemonade Change →](../../07-window-sorting-greedy/109-lemonade-change/)
