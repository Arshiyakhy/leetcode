<!--
Title: Find the Highest Altitude
Difficulty: Easy
Topic: Array, Prefix Sum
Link: https://leetcode.com/problems/find-the-highest-altitude/
Time: O(n)
Space: O(1)
Pattern: Running sum, track the max
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="1732. Find the Highest Altitude · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/find-the-highest-altitude/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

A biker starts at altitude 0. `gain[i]` is the change in altitude between points `i` and `i + 1`. Return the highest altitude reached.

| Input | Output |
| :-- | :-- |
| `gain = [-5, 1, 5, 0, -7]` | `1` |
| `gain = [-4, -3, -2, -1, 4, 3, 2]` | `0` |

## The idea

> [!TIP]
> Each altitude is a prefix sum of the gains. Keep a running total and remember the largest value it ever reaches, including the start at 0.

Altitude at point `i` = `0 + gain[0] + … + gain[i-1]`. Instead of storing every prefix sum, keep one running total and update the maximum as you go.

## The code

```python
class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        altitude = 0
        best = altitude
        for i in range(len(gain)):
            now = altitude + gain[i]
            best = max(best, now)
            altitude = now
        return best
```

- `best` starts at 0 because the starting point counts.
- `altitude` is the running prefix sum.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Prefix sum on the fly.** When you only need the max (or min) of the prefix sums, a running total plus one variable is enough.

## Edge cases

- All gains negative → the start, `0`, is the highest.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
