# 300. Longest Increasing Subsequence

**Link:** https://leetcode.com/problems/longest-increasing-subsequence/
**Difficulty:** Medium
**Topic:** Dynamic Programming

## Problem

Return the length of the longest **strictly increasing** subsequence of `nums`.

## The Key Insight

Let `LIS[i]` = length of the longest increasing subsequence **starting** at `i`. It's `1` plus the best `LIS[j]` for any later `j` with `nums[j] > nums[i]`. Fill it right-to-left so every `LIS[j]` is ready when needed.

## Approach (your solution)

```python
class Solution:
    def lengthOfLIS(self, nums: List[int]) -> int:
        LIS = [1] * len(nums)

        for i in range(len(nums) - 1, -1, -1):
            for j in range(i + 1, len(nums)):
                if nums[i] < nums[j]:
                    LIS[i] = max(LIS[i], 1 + LIS[j])
        return max(LIS)
```

- Initialize `LIS = [1] * n` (each element alone).
- For `i` from the end: check every `j > i`; if `nums[i] < nums[j]`, try `1 + LIS[j]`.
- Answer is `max(LIS)` — the sequence can start anywhere.

## Complexity

- **Time:** O(n²).
- **Space:** O(n).

## Pattern to Remember

**DP over "best subsequence starting/ending at i."** Follow-up: O(n log n) with patience sorting (`bisect_left` into a `tails` array).

## Edge Cases Handled

- All equal → strictly increasing means length `1`.
- Strictly decreasing → `1`.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
