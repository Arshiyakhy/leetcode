<!--
Title: Minimum Path Sum
Difficulty: Medium
Topic: Array, Dynamic Programming, Matrix
Link: https://leetcode.com/problems/minimum-path-sum/
Time: O(m · n)
Space: O(m · n)
Pattern: Grid DP: min(up, left) + cell
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="64. Minimum Path Sum · Medium · O(m · n) time, O(m · n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/minimum-path-sum/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given a grid of non-negative numbers, find the path from the top-left to the bottom-right (moving only right or down) with the smallest sum.

| Input | Output |
| :-- | :-- |
| `grid = [[1,3,1],[1,5,1],[4,2,1]]` | `7` (1→3→1→1→1) |

## The idea

> [!TIP]
> You reach a cell from above or from the left, so its best cost is its own value plus the cheaper of those two.

Same shape as Unique Paths, but with `min` instead of `+`. The first row and column have only one way in, so they're running sums; every other cell takes the cheaper neighbour.

## The code

```python
class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        dp = [[0] * cols for _ in range(rows)]
        dp[0][0] = grid[0][0]
        for j in range(1, cols):
            dp[0][j] = dp[0][j - 1] + grid[0][j]
        for i in range(1, rows):
            dp[i][0] = dp[i - 1][0] + grid[i][0]
        for x in range(1, rows):
            for y in range(1, cols):
                dp[x][y] = min(dp[x - 1][y], dp[x][y - 1]) + grid[x][y]
        return dp[-1][-1]
```

- `dp[0][0] = grid[0][0]`.
- First row: only from the left. First column: only from above.
- Inside: `dp[x][y] = min(dp[x-1][y], dp[x][y-1]) + grid[x][y]`.
- Space can drop to O(n) with one row, or O(1) by writing into `grid` itself.

## Complexity

- **Time:** O(m · n)
- **Space:** O(m · n)

## Pattern to remember

> [!IMPORTANT]
> **Grid DP: combine the cell above and the cell to the left.** Count paths with `+`, cheapest path with `min`.

## Edge cases

- Single cell → its value.
- Single row or column → the plain sum.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
