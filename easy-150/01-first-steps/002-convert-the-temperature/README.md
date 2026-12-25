# 2. Convert the Temperature

LeetCode 2469 · Easy · First Steps: Numbers · [Solve it on LeetCode](https://leetcode.com/problems/convert-the-temperature)

## The question

You get a temperature in Celsius. Return a list with two values: the same temperature in Kelvin, then in Fahrenheit.

- Kelvin = Celsius + 273.15
- Fahrenheit = Celsius × 1.80 + 32

```text
Input:  celsius = 30
Answer: [303.15, 86]
```

## The idea

The formulas are given, so just turn each one into a line of code. Then return both results in one list, **in the right order**.

## See it step by step

![Step-by-step picture: Convert the Temperature](steps.svg)

<details>
<summary>The same steps as text</summary>

1. Kelvin: add 273.15
2. Fahrenheit: multiply by 1.80, then add 32

Answer: \[303.15, 86\]

</details>

## The code

```python
class Solution:
    def convertTemperature(self, celsius):
        kelvin = celsius + 273.15
        fahrenheit = celsius * 1.80 + 32
        return [kelvin, fahrenheit]
```

You can run it yourself: [`solution.py`](solution.py)

## How fast is it?

- Time: **O(1)** — two small calculations.
- Memory: **O(1)** — the list always has two items.

## Common mistake

Returning Fahrenheit first. The order must be `[kelvin, fahrenheit]`.

---

[← Add Two Integers](../../01-first-steps/001-add-two-integers/) · [All 150 questions](../../README.md) · [Smallest Even Multiple →](../../01-first-steps/003-smallest-even-multiple/)
