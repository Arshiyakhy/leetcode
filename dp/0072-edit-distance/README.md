<!--
Title: Edit Distance
Difficulty: Medium
Topic: Dynamic Programming, String, 2D DP
Link: https://leetcode.com/problems/edit-distance/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="72. Edit Distance · Medium · O(m · n) time, O(m · n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/edit-distance/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given two words, return the minimum number of single-letter edits (insert, delete or replace) that turn `word1` into `word2`.

| Input | Output |
| :-- | :-- |
| `word1 = "horse"`, `word2 = "ros"` | `3` (horse → rorse → rose → ros) |
| `word1 = "intention"`, `word2 = "execution"` | `5` |

## The idea

> [!TIP]
> dp[i][j] = edits to turn word1[:i] into word2[:j]. Same last letter: copy the diagonal. Different: 1 + the cheapest of delete (up), insert (left) and replace (diagonal).

Look at the last letter of each prefix. If they **match**, they cost nothing: the answer is whatever it took for both shorter prefixes, `dp[i-1][j-1]`. If they **differ**, the last move was one of three edits, each pointing at a neighbouring cell:

- **delete** `word1[i-1]` → `dp[i-1][j]` (up)
- **insert** `word2[j-1]` → `dp[i][j-1]` (left)
- **replace** one with the other → `dp[i-1][j-1]` (diagonal)

Take the cheapest and add 1. The first row and column are the cost of building from, or down to, an empty string: one edit per letter.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 72. Edit Distance" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        r = len(word1) + 1
        c = len(word2) + 1
        dp = [[0] * c for _ in range(r)]
        for y in range(1, c):
            dp[0][y] = dp[0][y - 1] + 1
        for x in range(1, r):
            dp[x][0] = dp[x - 1][0] + 1
        for i in range(1, r):
            for j in range(1, c):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1
        return dp[-1][-1]
```

- Same `(len1 + 1) × (len2 + 1)` table as Longest Common Subsequence, but here the edges aren't zero: `dp[0][j] = j` and `dp[i][0] = i`.
- `dp[i][j]` compares `word1[i - 1]` with `word2[j - 1]` because of the padding row and column.
- On a match there is no `+ 1`: equal letters are free.

## Complexity

- **Time:** O(m · n), every cell filled once.
- **Space:** O(m · n), reducible to O(n) by keeping only the previous row (plus the old diagonal value).

## Pattern to remember

> [!IMPORTANT]
> **Two strings → 2D DP over prefixes.** Edit Distance is the minimum version of LCS: match → diagonal, mismatch → 1 + min(up, left, diagonal), with edges counting 0, 1, 2, …

## Edge cases

- One word empty → the other's length (all inserts or all deletes).
- Identical words → `0`.
- No letters in common → roughly the longer length (replace the overlap, insert or delete the rest).

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
