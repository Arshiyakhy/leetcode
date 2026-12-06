<!--
Title: Find the Pivot Integer
Difficulty: Easy
Topic: Math, Prefix Sum
Link: https://leetcode.com/problems/find-the-pivot-integer/
Time: O(n)
Space: O(1)
Pattern: Total minus prefix gives the suffix
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="2485. Find the Pivot Integer · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/find-the-pivot-integer/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Find `x` such that `1 + 2 + … + x` equals `x + (x + 1) + … + n`. Return `-1` if there is none.

| Input | Output |
| :-- | :-- |
| `n = 8` | `6` (1+…+6 = 6+7+8 = 21) |
| `n = 1` | `1` |
| `n = 4` | `-1` |

## The idea

> [!TIP]
> Compute the total once with n(n+1)/2. Then the right sum at x is total − left sum + x, no second loop needed.

Both sums include `x`. With the total known, the right side is everything not on the left, plus `x` itself, so one running left sum is enough.

## The code

```python
class Solution(object):
    def pivotInteger(self, n):
        """
        :type n: int
        :rtype: int
        """
        total = n * (n + 1) // 2
        left_sum = 0
        for x in range(1, n + 1):
            left_sum += x
            right_sum = total - left_sum + x
            if left_sum == right_sum:
                return x
        return -1
```

- `total = n * (n + 1) // 2` is the sum `1..n`.
- `right_sum = total - left_sum + x` adds `x` back because it belongs to both sides.
- O(1) follow-up: the condition simplifies to `x² = total`, so `x = isqrt(total)` if that squares back exactly.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Prefix sum + total = suffix sum.** Any "left part equals right part" question can use one running sum and a precomputed total.

## Edge cases

- `n = 1` → `1` (both sides are just 1).
- No pivot → loop ends → `-1`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
