# 198. House Robber

**Link:** https://leetcode.com/problems/house-robber/
**Difficulty:** Medium
**Topic:** Dynamic Programming, Memoization

## Problem

Each house has some money; you can't rob two adjacent houses. Return the maximum you can rob.

## The Key Insight

Here `f(i)` = the best total **if you rob house `i`** (and it's the last one robbed). The previous robbed house must be `i - 2` or `i - 3` — skipping more than two houses in a row is never better, because you could always also rob the one in the middle. The answer is the best of ending at the last or second-to-last house.

## Approach (your solution)

```python
class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {}

        def f(i):
            if i < 0:
                return 0
            if i in memo:
                return memo[i]
            memo[i] = max(f(i - 2), f(i - 3)) + nums[i]
            return memo[i]

        return max(f(n - 1), f(n - 2))
```

- Top-down recursion with a `memo` dict.
- `f(i) = nums[i] + max(f(i-2), f(i-3))`, with `f(negative) = 0`.
- Return `max(f(n-1), f(n-2))`.

**Common alternative:** let `f(i)` = best using houses `0..i` (robbing `i` optional): `f(i) = max(f(i-1), f(i-2) + nums[i])`. That leads to the O(1)-space two-variable loop.

## Complexity

- **Time:** O(n) — each `i` is computed once.
- **Space:** O(n) — memo and recursion stack.

## Pattern to Remember

**Take / skip DP.** Reused in House Robber II (run it twice on the circular array) and Delete and Earn.

## Edge Cases Handled

- One house → `f(-1) = 0`, so `max(nums[0], 0)` works.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
