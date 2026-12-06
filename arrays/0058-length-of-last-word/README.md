<!--
Title: Length of Last Word
Difficulty: Easy
Topic: String
Link: https://leetcode.com/problems/length-of-last-word/
Time: O(n)
Space: O(n)
Pattern: Strip, split, take the last
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="58. Length of Last Word · Easy · O(n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/length-of-last-word/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given a string of words and spaces, return the length of the last word.

| Input | Output |
| :-- | :-- |
| `s = "Hello World"` | `5` |
| `s = "   fly me   to   the moon  "` | `4` |

## The idea

> [!TIP]
> Trailing spaces are the only trap. Strip them, split, and measure the last piece.

`strip()` removes the trailing spaces, so the last element of `split(" ")` is the last word even if there are several spaces between words.

## The code

```python
class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        s = s.strip().split(" ")
        return len(s[-1])
```

- `split()` with no argument would also collapse repeated spaces.
- O(1)-space version: walk backwards from the end, skip spaces, then count letters until the next space.

## Complexity

- **Time:** O(n)
- **Space:** O(n)

## Pattern to remember

> [!IMPORTANT]
> **Scan from the end** when only the tail matters.

## Edge cases

- Trailing spaces → removed by `strip()`.
- Single word → its full length.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
