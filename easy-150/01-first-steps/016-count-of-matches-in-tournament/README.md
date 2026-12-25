# 16. Count of Matches in Tournament

LeetCode 1688 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/count-of-matches-in-tournament)

## The question

`n` teams play a tournament. In each round teams play in pairs, and the losers go home. If the number of teams is odd, one lucky team goes to the next round without playing. Return how many matches are played until one winner is left.

```text
Input:  n = 7
Answer: 6
```

## The idea

The simple way is to follow the rounds and add up the matches.

- Matches in a round = `n // 2`
- Teams left = `n - matches` (each match sends one team home)

**Nice shortcut:** every match knocks out exactly one team. To go from `n` teams to 1 winner you must knock out `n - 1` teams. So the answer is always `n - 1`.

## See it step by step

![Step-by-step picture: Count of Matches in Tournament](steps.svg)

<details>
<summary>The same steps as text</summary>

1. 7 teams play 3 matches. 4 teams go on.
2. 4 teams play 2 matches. 2 teams go on.
3. 2 teams play 1 match. 1 team is left: the winner.

Answer: 6

</details>

## The code

```python
class Solution:
    def numberOfMatches(self, n):
        played = 0
        while n > 1:
            matches = n // 2
            n = n - matches
            played += matches
        return played
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(log n)** — about half the teams leave in each round. The shortcut `n - 1` is O(1).
- Memory: **O(1)** — two counters.

## Common mistake

Forgetting the lucky team when `n` is odd. `n - matches` already includes it.

---

[← Palindrome Number](../../01-first-steps/015-palindrome-number/) · [All 150 questions](../../README.md) · [Pass the Pillow →](../../01-first-steps/017-pass-the-pillow/)
