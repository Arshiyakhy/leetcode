<!--
Title: Unique Paths
Difficulty: Medium
Topic: Dynamic Programming, Grid
Link: https://leetcode.com/problems/unique-paths/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="62. Unique Paths · Medium · O(m · n) time, O(m · n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/unique-paths/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

A robot on an `m × n` grid starts top-left and can only move right or down. How many unique paths reach the bottom-right?

## The idea

> [!TIP]
> You can only arrive from above or from the left, so paths(r, c) = paths(r − 1, c) + paths(r, c − 1). Edges have exactly 1 path.

You reach `(r, c)` only from above `(r-1, c)` or from the left `(r, c-1)`, so `paths(r, c) = paths(r-1, c) + paths(r, c-1)`. Every cell in the first row or column has exactly one path.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 62. Unique Paths" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def uniquePaths(self, m: int, n: int) -> int:
        dp = [[1] * n for _ in range(m)]  # first row and column are all ones
        for r in range(1, m):
            for c in range(1, n):
                dp[r][c] = dp[r - 1][c] + dp[r][c - 1]

        return dp[-1][-1]
```

- Initialize the whole grid to `1` (handles the first row and column).
- Fill the rest row by row with the recurrence.
- Return `dp[-1][-1]`.

## Complexity

- **Time:** O(m · n).
- **Space:** O(m · n) — reducible to O(n) by keeping one row.

## Pattern to remember

> [!IMPORTANT]
> **2D grid DP.** Closed form: `C(m + n - 2, m - 1)` (choose which of the moves are downs).

## Edge cases

- `1 × 1` grid → `1`.
- Single row or column → `1`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
