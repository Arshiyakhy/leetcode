# 62. Unique Paths

**Link:** https://leetcode.com/problems/unique-paths/
**Difficulty:** Medium
**Topic:** Dynamic Programming, Grid

## Problem

A robot on an `m × n` grid starts top-left and can only move right or down. How many unique paths reach the bottom-right?

## The Key Insight

You reach `(r, c)` only from above `(r-1, c)` or from the left `(r, c-1)`, so `paths(r, c) = paths(r-1, c) + paths(r, c-1)`. Every cell in the first row or column has exactly one path.

## Approach (your solution)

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

## Pattern to Remember

**2D grid DP.** Closed form: `C(m + n - 2, m - 1)` (choose which of the moves are downs).

## Edge Cases Handled

- `1 × 1` grid → `1`.
- Single row or column → `1`.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
