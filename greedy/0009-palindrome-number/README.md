<!--
Title: Palindrome Number
Difficulty: Easy
Topic: Math
Link: https://leetcode.com/problems/palindrome-number/
Time: O(log x)
Space: O(log x)
Pattern: Compare with the reverse
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="9. Palindrome Number · Easy · O(log x) time, O(log x) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/palindrome-number/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return whether the integer `x` reads the same forwards and backwards.

| Input | Output |
| :-- | :-- |
| `x = 121` | `true` |
| `x = -121` | `false` |
| `x = 10` | `false` |

## The idea

> [!TIP]
> Turn it into a string and compare it with its reverse.

A negative number starts with '-', so it can never match its reverse. That's handled for free by the string comparison.

## The code

```python
class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        s = str(x)
        return s == s[::-1]
```

- `s[::-1]` reverses the string.
- Follow-up without strings: reverse the second half of the digits (`rev = rev * 10 + x % 10` while `x > rev`) and compare with the first half. Numbers ending in 0 (except 0) are never palindromes.

## Complexity

- **Time:** O(log x)
- **Space:** O(log x)

## Pattern to remember

> [!IMPORTANT]
> **Reverse and compare**, or reverse only half to avoid overflow and extra space.

## Edge cases

- Negative → `False`.
- Trailing zero (`10`) → `False`.
- Single digit → `True`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
