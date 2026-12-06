<!--
Title: Longest Common Prefix
Difficulty: Easy
Topic: Array, String
Link: https://leetcode.com/problems/longest-common-prefix/
Time: O(n log n · m)
Space: O(1) extra
Pattern: Sort, compare first and last
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="14. Longest Common Prefix · Easy · O(n log n · m) time, O(1) extra space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/longest-common-prefix/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return the longest prefix shared by every string in the list, or `""` if there's none.

| Input | Output |
| :-- | :-- |
| `strs = ["flower","flow","flight"]` | `"fl"` |
| `strs = ["dog","racecar","car"]` | `""` |

## The idea

> [!TIP]
> After sorting, the first and last strings are the most different. Whatever prefix they share, every string in between shares too.

Sorted order groups strings by their prefixes. Any character where the first and last agree must be shared by everything between them, so comparing just those two is enough.

## The code

```python
class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if not strs:
            return ""
        strs.sort()
        first = strs[0]
        last = strs[-1]
        i = 0
        while i < len(first) and i < len(last) and first[i] == last[i]:
            i = i + 1
        return first[:i]
```

- `i` walks while both strings have a character at `i` and they match.
- Without sorting: compare character by character across all strings (vertical scan), O(total characters).

## Complexity

- **Time:** O(n log n · m)
- **Space:** O(1) extra

## Pattern to remember

> [!IMPORTANT]
> **Sorting puts the extremes at the ends.** Comparing only the first and last element can answer a question about the whole list.

## Edge cases

- Empty list → `""`.
- One string → the string itself.
- An empty string in the list → `""`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
