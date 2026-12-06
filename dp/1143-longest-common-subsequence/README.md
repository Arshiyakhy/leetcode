<!--
Title: Longest Common Subsequence
Difficulty: Medium
Topic: Dynamic Programming, String, 2D DP
Link: https://leetcode.com/problems/longest-common-subsequence/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="1143. Longest Common Subsequence · Medium · O(m · n) time, O(m · n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/longest-common-subsequence/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given two strings `text1` and `text2`, return the length of their longest common subsequence: characters in the same order, not necessarily next to each other. Return `0` if there is none.

| Input | Output |
| :-- | :-- |
| `text1 = "abcde"`, `text2 = "ace"` | `3` (`"ace"`) |
| `text1 = "abc"`, `text2 = "def"` | `0` |

## The idea

> [!TIP]
> dp[i][j] = LCS of text1[:i] and text2[:j]. If the last characters match, extend the diagonal by 1; otherwise drop one of them and keep the better of up and left.

Look at the last character of each prefix. If they **match**, that character can end the common subsequence, so the answer is the LCS of both shorter prefixes plus one: `dp[i-1][j-1] + 1`. If they **differ**, at least one of them isn't in the LCS, so try dropping each and keep the better: `max(dp[i-1][j], dp[i][j-1])`.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 1143. Longest Common Subsequence" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        r = len(text1) + 1
        c = len(text2) + 1
        dp = [[0] * c for _ in range(r)]
        for i in range(1, r):
            for j in range(1, c):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp[-1][-1]
```

- The table is `(len1 + 1) × (len2 + 1)`. Row `0` and column `0` stand for an empty prefix, so they stay `0` and no bounds checks are needed.
- Because of that padding, `dp[i][j]` compares `text1[i - 1]` with `text2[j - 1]`. This off-by-one is the easy thing to get wrong.
- `[[0] * c for _ in range(r)]` makes independent rows (`[[0] * c] * r` would share one row).

## Complexity

- **Time:** O(m · n), every cell filled once.
- **Space:** O(m · n), reducible to O(min(m, n)) by keeping only the previous row.

## Pattern to remember

> [!IMPORTANT]
> **Two strings → 2D DP over prefixes: match → diagonal + 1, mismatch → max(up, left).** The same table shape solves Edit Distance, Distinct Subsequences and Interleaving String.

## Edge cases

- No common characters → `0`.
- Identical strings → their full length.
- One empty string → only the zero row or column → `0`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
