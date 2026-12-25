# 6. Fizz Buzz

LeetCode 412 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/fizz-buzz)

## The question

Count from 1 to `n` and build a list of words:

- divisible by 3 **and** 5 → `"FizzBuzz"`
- divisible by 3 only → `"Fizz"`
- divisible by 5 only → `"Buzz"`
- anything else → the number itself, as text

```text
Input:  n = 6
Answer: ["1", "2", "Fizz", "4", "Buzz", "Fizz"]
```

## The idea

Loop from 1 to `n`. For each number ask the questions **in the right order**. The "both" question must come first. If you ask "divisible by 3?" first, then 15 becomes `"Fizz"` and never reaches the "both" check.

A number divisible by 3 and 5 is divisible by 15, so `i % 15 == 0` checks both.

## See it step by step

![Step-by-step picture: Fizz Buzz](steps.svg)

<details>
<summary>The same steps as text</summary>

1. i = 1: not divisible by 3 or 5 → write "1"
2. i = 2: not divisible by 3 or 5 → write "2"
3. i = 3: divisible by 3 → write "Fizz"
4. i = 4: not divisible by 3 or 5 → write "4"
5. i = 5: divisible by 5 → write "Buzz"
6. i = 6: divisible by 3 → write "Fizz"

Answer: \["1", "2", "Fizz", "4", "Buzz", "Fizz"\]

</details>

## The code

```python
class Solution:
    def fizzBuzz(self, n):
        answer = []
        for i in range(1, n + 1):
            if i % 15 == 0:
                word = "FizzBuzz"
            elif i % 3 == 0:
                word = "Fizz"
            elif i % 5 == 0:
                word = "Buzz"
            else:
                word = str(i)
            answer.append(word)
        return answer
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(n)** — one step for every number from 1 to n.
- Memory: **O(n)** — the answer list has n words.

## Common mistake

Checking 3 or 5 before checking both.

---

[← Calculate Delayed Arrival Time](../../01-first-steps/005-calculate-delayed-arrival-time/) · [All 150 questions](../../README.md) · [Subtract the Product and Sum of Digits of an Integer →](../../01-first-steps/007-subtract-the-product-and-sum-of-digits-of-an-integer/)
