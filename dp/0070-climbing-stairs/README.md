# 70. Climbing Stairs

**Link:** https://leetcode.com/problems/climbing-stairs/
**Difficulty:** Easy
**Topic:** Dynamic Programming

## Problem

You climb `n` stairs taking 1 or 2 steps at a time. How many distinct ways can you reach the top?

## The Key Insight

To land on stair `i`, your last move came from `i - 1` (one step) or `i - 2` (two steps). So `ways(i) = ways(i-1) + ways(i-2)` — the Fibonacci recurrence.

## Approach (your solution)

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        return dp[n]
```

- `dp[0] = dp[1] = 1` (one way to stand at the bottom / reach step 1).
- Fill `dp[2..n]` bottom-up.
- Space optimization: only the last two values are needed, so two variables suffice.

## Complexity

- **Time:** O(n).
- **Space:** O(n) (O(1) with two variables).

## Pattern to Remember

**1D DP: answer at `i` depends on a few previous answers.** Foundation for House Robber, Decode Ways, Min Cost Climbing Stairs.

## Edge Cases Handled

- `n = 1` → `dp[1] = 1`.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
