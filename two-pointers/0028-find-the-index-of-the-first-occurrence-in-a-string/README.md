<!--
Title: Find the Index of the First Occurrence in a String
Difficulty: Easy
Topic: Two Pointers, String, String Matching
Link: https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
Time: O((n − m) · m)
Space: O(m)
Pattern: Slide a window the size of the needle
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="28. Find the Index of the First Occurrence in a String · Easy · O((n − m) · m) time, O(m) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return the index of the first occurrence of `needle` in `haystack`, or `-1` if it isn't there.

| Input | Output |
| :-- | :-- |
| `haystack = "sadbutsad"`, `needle = "sad"` | `0` |
| `haystack = "leetcode"`, `needle = "leeto"` | `-1` |

## The idea

> [!TIP]
> Try every start position where the needle still fits and compare that slice with the needle.

The last useful start is `len(haystack) - len(needle)`; any later and the needle would run off the end. The first matching slice is the answer.

## The code

```python
class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        # Edge case: empty needle should return 0
        if needle == "":
            return 0

        # Scan haystack up to where needle can still fit
        for i in range(len(haystack) - len(needle) + 1):
            # Compare substring of haystack with needle
            if haystack[i:i + len(needle)] == needle:
                return i
        return -1
```

- `range(len(haystack) - len(needle) + 1)` covers exactly the starts where it fits.
- Each slice comparison is O(m), so the worst case is O((n − m) · m).
- KMP brings it to O(n + m) by never re-reading haystack characters.

## Complexity

- **Time:** O((n − m) · m)
- **Space:** O(m)

## Pattern to remember

> [!IMPORTANT]
> **Fixed-size sliding window for matching.** KMP or rolling hash (Rabin-Karp) when the brute force is too slow.

## Edge cases

- Needle longer than haystack → the range is empty → `-1`.
- Empty needle → `0` (handled explicitly).

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
