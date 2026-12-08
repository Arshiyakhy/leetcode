<!--
Title: Coin Change
Difficulty: Medium
Topic: Dynamic Programming, Memoization
Link: https://leetcode.com/problems/coin-change/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="322. Coin Change · Medium · O(amount · coins) time, O(amount) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/coin-change/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given coin denominations and an `amount`, return the fewest coins that make up that amount (unlimited coins of each kind), or `-1`.

## The idea

> [!TIP]
> f(a) = fewest coins for amount a. Try each coin as the last one: 1 + f(a − coin), keep the minimum. Memo stops repeated work.

Greedy (always take the biggest coin) fails, e.g. coins `[1, 3, 4]`, amount `6`. Instead: the best for amount `a` is `1 +` the best for `a - coin`, minimized over every coin. Overlapping subproblems → memoize.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 322. Coin Change" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def f(a):
            if a == 0:
                return 0
            if a < 0:
                return float('inf')
            if a in memo:
                return memo[a]
            best = float('inf')
            for coin in coins:
                best = min(best, f(a - coin) + 1)
            memo[a] = best
            return memo[a]

        result = f(amount)
        return -1 if result == float('inf') else result
```

- `f(0) = 0`; `f(negative) = inf` (impossible).
- `f(a) = min(f(a - coin) + 1 for coin in coins)`.
- Memoize in a dict; convert `inf` to `-1` at the end.
- Bottom-up version: `dp = [inf] * (amount + 1)`, `dp[0] = 0`, fill `1..amount` — same recurrence, no recursion-depth risk for big amounts.

## Another way I solved it

Bottom-up: fill `dp[a]`, the fewest coins for amount `a`, from `0` up to `amount`.

```python
class Solution:
    def coinChange(self, coins: list[int], amount: int) -> int:
        dp = [float('inf')] * (amount + 1)
        dp[0] = 0
        for a in range(1, amount + 1):
            for coin in coins:
                if coin <= a:
                    dp[a] = min(dp[a], dp[a - coin] + 1)
        return -1 if dp[amount] == float('inf') else dp[amount]
```

- Same recurrence as the memo version: `dp[a] = min(dp[a - coin] + 1)` over coins that fit.
- No recursion, so no depth limit for large amounts, and it ran about twice as fast (479 ms against 1,019 ms).

Accepted on LeetCode in 479 ms.

## Complexity

- **Time:** O(amount · len(coins)).
- **Space:** O(amount).

## Pattern to remember

> [!IMPORTANT]
> **Unbounded knapsack / min-coins DP.** Sister problem: Coin Change II (count the ways instead of minimizing).

## Edge cases

- `amount = 0` → `0`.
- Unreachable amount → stays `inf` → `-1`.
- Large `amount` with recursion can hit Python's recursion limit; bottom-up avoids that.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
