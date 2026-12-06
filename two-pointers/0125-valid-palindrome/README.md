<!--
Title: Valid Palindrome
Difficulty: Easy
Topic: Two Pointers, String
Link: https://leetcode.com/problems/valid-palindrome/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="125. Valid Palindrome · Easy · O(n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/valid-palindrome/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

A phrase is a palindrome if, after lowercasing and removing all non-alphanumeric characters, it reads the same forward and backward. Return whether `s` is one.

## The idea

> [!TIP]
> Lowercase and keep only letters and digits. A palindrome reads the same reversed, so compare the cleaned list with its reverse.

Normalize first, then compare. Lowercase the string, keep only `isalnum()` characters, and check the cleaned sequence against its reverse.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 125. Valid Palindrome" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        d = []
        s = s.lower()
        for char in s:
            if char.isalnum():
                d.append(char)
        return d == d[::-1]
```

- Build a list `d` of lowercase alphanumeric chars.
- `d == d[::-1]` compares it to its reverse.

**Follow-up (O(1) space):** use two pointers `l`, `r` moving inward, skipping non-alphanumerics, comparing `s[l].lower()` with `s[r].lower()`. That's the two-pointer version NeetCode lists this problem under.

## Complexity

- **Time:** O(n).
- **Space:** O(n) for the cleaned copy (O(1) with the two-pointer version).

## Pattern to remember

> [!IMPORTANT]
> **Two pointers from both ends** for symmetric checks. Normalize-then-compare is the quick version.

## Edge cases

- String with no alphanumerics (`" "`) → empty list, which is a palindrome → `True`.
- Digits count as alphanumeric (`"0P"` → `False`).

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
