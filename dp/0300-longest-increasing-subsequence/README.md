<!--
Title: Longest Increasing Subsequence
Difficulty: Medium
Topic: Dynamic Programming
Link: https://leetcode.com/problems/longest-increasing-subsequence/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="300. Longest Increasing Subsequence · Medium · O(n²) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/longest-increasing-subsequence/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return the length of the longest **strictly increasing** subsequence of `nums`.

## The idea

> [!TIP]
> LIS[i] = the longest increasing run that starts at i. Fill from the right: 1 + the best LIS[j] for any later, bigger nums[j].

Let `LIS[i]` = length of the longest increasing subsequence **starting** at `i`. It's `1` plus the best `LIS[j]` for any later `j` with `nums[j] > nums[i]`. Fill it right-to-left so every `LIS[j]` is ready when needed.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 300. Longest Increasing Subsequence" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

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

## Pattern to remember

> [!IMPORTANT]
> **DP over "best subsequence starting/ending at i."** Follow-up: O(n log n) with patience sorting (`bisect_left` into a `tails` array).

## Edge cases

- All equal → strictly increasing means length `1`.
- Strictly decreasing → `1`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
