<!--
Title: Calculate Amount Paid in Taxes
Difficulty: Easy
Topic: Array, Simulation
Link: https://leetcode.com/problems/calculate-amount-paid-in-taxes/
Time: O(b)
Space: O(1)
Pattern: Walk the brackets, tax each slice
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="2303. Calculate Amount Paid in Taxes · Easy · O(b) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/calculate-amount-paid-in-taxes/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

`brackets[i] = [upper, percent]` means income between the previous upper bound and `upper` is taxed at `percent`. Return the total tax on `income`.

| Input | Output |
| :-- | :-- |
| `brackets = [[3,50],[7,10],[12,25]]`, `income = 10` | `2.65` |

## The idea

> [!TIP]
> Each bracket taxes only the slice of income between the previous bound and its own upper bound.

Go bracket by bracket. The amount taxed in a bracket is the smaller of what's left of the income and the bracket's width (`upper - prev`). Subtract it and move on until nothing is left.

## The code

```python
class Solution:
    def calculateTax(self, brackets: List[List[int]], income: int) -> float:
        tax = 0
        prev = 0
        for upper, percent in brackets:
            taxable = min(income, upper - prev)
            tax += taxable * percent / 100
            income -= taxable
            prev = upper
            if income == 0:
                break
        return tax
```

- `taxable = min(income, upper - prev)` is the slice that falls in this bracket.
- `income` shrinks as it's taxed, so `break` once it reaches 0.
- `prev = upper` sets up the next bracket's lower bound.

## Complexity

- **Time:** O(b)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Piecewise accumulation.** Split a value across consecutive ranges and handle each piece; the same shape as progressive tax, tiered pricing or shipping rates.

## Edge cases

- Income 0 → tax 0.
- Income above the last bracket can't happen (the problem guarantees it's covered).

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
