# 322. Coin Change

**Link:** https://leetcode.com/problems/coin-change/
**Difficulty:** Medium
**Topic:** Dynamic Programming, Memoization

## Problem

Given coin denominations and an `amount`, return the fewest coins that make up that amount (unlimited coins of each kind), or `-1`.

## The Key Insight

Greedy (always take the biggest coin) fails, e.g. coins `[1, 3, 4]`, amount `6`. Instead: the best for amount `a` is `1 +` the best for `a - coin`, minimized over every coin. Overlapping subproblems → memoize.

## Approach (your solution)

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

## Complexity

- **Time:** O(amount · len(coins)).
- **Space:** O(amount).

## Pattern to Remember

**Unbounded knapsack / min-coins DP.** Sister problem: Coin Change II (count the ways instead of minimizing).

## Edge Cases Handled

- `amount = 0` → `0`.
- Unreachable amount → stays `inf` → `-1`.
- Large `amount` with recursion can hit Python's recursion limit; bottom-up avoids that.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
