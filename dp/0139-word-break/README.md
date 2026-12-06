<!--
Title: Word Break
Difficulty: Medium
Topic: Dynamic Programming, Memoization, String
Link: https://leetcode.com/problems/word-break/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="139. Word Break · Medium · O(n · m · L) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/word-break/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return whether `s` can be split into a sequence of one or more dictionary words (words may be reused).

## The idea

> [!TIP]
> f(i) asks: can the first i letters be split into words? It's true if some word ends at i and f(i − len(word)) is true.

`f(i)` = can the prefix `s[:i]` be segmented? It can if some dictionary word is a **suffix** of that prefix and the part before it, `s[:i - len(word)]`, can also be segmented. Base case: the empty prefix (`i = 0`) is trivially segmentable.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 139. Word Break" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}

        def f(i):
            if i == 0:
                return True
            if i in memo:
                return memo[i]
            for word in wordDict:
                if i - len(word) < 0:
                    continue
                if s[:i].endswith(word):
                    if f(i - len(word)):
                        memo[i] = True
                        return memo[i]
            memo[i] = False
            return memo[i]

        return f(len(s))
```

- Recurse from `f(len(s))` downward.
- For each word that fits, check `s[:i].endswith(word)` and recurse on `i - len(word)`.
- Memoize both `True` and `False` results so each prefix is solved once.

## Complexity

- **Time:** O(n · m · L) — `n` prefixes × `m` words × O(L) to compare a word of length `L` (slicing `s[:i]` adds O(n) per check; `s.startswith(word, i - len(word))` would avoid the copy).
- **Space:** O(n) — memo + recursion depth.

## Pattern to remember

> [!IMPORTANT]
> **Prefix DP: `dp[i]` depends on `dp[i - len(piece)]`.** Bottom-up form: `dp[0] = True`, then `dp[i] = any(dp[i - len(w)] and s[i - len(w):i] == w)`.

## Edge cases

- Reusing words (`"applepenapple"`) is naturally allowed.
- `"catsandog"` — greedy would fail; DP explores every split.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
