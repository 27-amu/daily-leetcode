# 17. Pass the Pillow

LeetCode 2582 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/pass-the-pillow)

## The question

`n` people stand in a line, numbered 1 to `n`. Person 1 holds a pillow. Every second the pillow goes to the next person. When it reaches the end of the line it comes back the other way. Return who holds it after `time` seconds.

```text
Input:  n = 4, time = 5
Answer: 2
```

## The idea

Keep two things: **where** the pillow is, and **which way** it moves (`+1` or `-1`).

Every second, move one place. If you are now at person 1 or person `n`, turn around.

## See it step by step

![Step-by-step picture: Pass the Pillow](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Second 1: person 2 has the pillow.
2. Second 2: person 3 has the pillow.
3. Second 3: person 4 has the pillow. End of the line, so turn around.
4. Second 4: person 3 has the pillow.
5. Second 5: person 2 has the pillow.

Answer: 2

</details>

## The code

```python
class Solution:
    def passThePillow(self, n, time):
        person = 1
        step = 1
        for second in range(1, time + 1):
            person += step
            if person == n or person == 1:
                step = -step
        return person
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(time)** — one step for each second. (There is also a maths shortcut using `%`.)
- Memory: **O(1)** — two variables.

## Common mistake

Moving past the end of the line. Turn around **when you reach** the end, not one step later.

---

[← Count of Matches in Tournament](../../01-first-steps/016-count-of-matches-in-tournament/) · [All 150 questions](../../README.md) · [Three Divisors →](../../01-first-steps/018-three-divisors/)
