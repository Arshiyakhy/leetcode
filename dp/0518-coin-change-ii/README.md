<!--
Title: Coin Change II
Difficulty: Medium
Topic: Dynamic Programming, Array, 2D DP
Link: https://leetcode.com/problems/coin-change-ii/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="518. Coin Change II · Medium · O(n · amount) time, O(n · amount) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/coin-change-ii/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given coin values `coins` (unlimited supply of each) and an `amount`, return how many **combinations** of coins add up to `amount`. Order doesn't matter: `1+2+2` and `2+1+2` are the same combination.

| Input | Output |
| :-- | :-- |
| `amount = 5`, `coins = [1, 2, 5]` | `4` (5 · 2+2+1 · 2+1+1+1 · 1+1+1+1+1) |
| `amount = 3`, `coins = [2]` | `0` |

## The idea

> [!TIP]
> dp[i][a] = ways to make amount a with the first i coins. Either never use coin i (the cell above) or use it at least once (the same row, coin to the left). Add the two.

Split the combinations for amount `a` by whether they use coin `i`:

- **Never use it:** that's every combination of the first `i - 1` coins, `dp[i-1][a]` (up).
- **Use it at least once:** take one coin `i` away and you're left with `a - coin`, still allowed to use coin `i` again, so `dp[i][a - coin]` (same row, to the left).

The two groups don't overlap and cover everything, so add them. Going coin by coin is what stops `1+2` and `2+1` from being counted twice.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 518. Coin Change II" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        row = len(coins) + 1
        col = amount + 1
        dp = [[0] * col for _ in range(row)]
        for c in range(1, col):
            dp[0][c] = 0
        for r in range(row):
            dp[r][0] = 1
        for x in range(1, row):
            for y in range(1, col):
                if (y - coins[x - 1]) >= 0:
                    dp[x][y] = dp[x - 1][y] + dp[x][y - coins[x - 1]]
                else:
                    dp[x][y] = dp[x - 1][y]
        return dp[-1][-1]
```

- Row `0` means "no coins": only amount `0` can be made (one way, take nothing). The `dp[0][c] = 0` loop is already true from the initial zeros.
- Column `0` is `1` in every row: there's exactly one way to make `0`.
- `coins[x - 1]` is row `x`'s coin, because of the padding row.
- The left neighbour is in the **same row** (`dp[x][...]`, not `dp[x - 1][...]`). That's what lets a coin be used more than once: the unbounded-knapsack signature.

## Complexity

- **Time:** O(n · amount), every cell filled once.
- **Space:** O(n · amount), reducible to O(amount) with one row: `dp[a] += dp[a - coin]` for each coin in an outer loop.

## Pattern to remember

> [!IMPORTANT]
> **Counting combinations with unlimited items → unbounded knapsack: `up + left by item`.** Loop over coins on the outside so each combination is counted once. Putting amounts on the outside would count orderings (that's Combination Sum IV).

## Edge cases

- `amount = 0` → `1` (the empty combination), even with no usable coins.
- No combination possible (`amount = 3`, `coins = [2]`) → `0`.
- A single coin equal to the amount → `1`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
