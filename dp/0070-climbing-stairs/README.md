<!--
Title: Climbing Stairs
Difficulty: Easy
Topic: Dynamic Programming
Link: https://leetcode.com/problems/climbing-stairs/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="70. Climbing Stairs · Easy · O(n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/climbing-stairs/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

You climb `n` stairs taking 1 or 2 steps at a time. How many distinct ways can you reach the top?

## The idea

> [!TIP]
> To reach step i your last move was 1 step (from i − 1) or 2 steps (from i − 2), so ways(i) = ways(i − 1) + ways(i − 2).

To land on stair `i`, your last move came from `i - 1` (one step) or `i - 2` (two steps). So `ways(i) = ways(i-1) + ways(i-2)` — the Fibonacci recurrence.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 70. Climbing Stairs" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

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

## Another way I solved it

Top-down: recurse from `n`, and write each answer in a memo dict so it's computed only once.

```python
class Solution:
    def climbStairs(self, n: int) -> int:
        memo = {}

        def f(k):
            if k == 0: return 1
            if k < 0: return 0
            if k in memo:             # have I already written down k?
                return memo[k]      # then just read it
            memo[k] = f(k-1) + f(k-2)   # compute and write it down
            return memo[k]

        return f(n)
```

- `f(k) = f(k-1) + f(k-2)`, with `f(0) = 1` and `f(negative) = 0` as base cases.
- Same O(n) time, but O(n) recursion depth too; the bottom-up table above has no recursion.

Accepted on LeetCode in 0 ms.

## Complexity

- **Time:** O(n).
- **Space:** O(n) (O(1) with two variables).

## Pattern to remember

> [!IMPORTANT]
> **1D DP: answer at `i` depends on a few previous answers.** Foundation for House Robber, Decode Ways, Min Cost Climbing Stairs.

## Edge cases

- `n = 1` → `dp[1] = 1`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
