# 125. Valid Palindrome

**Link:** https://leetcode.com/problems/valid-palindrome/
**Difficulty:** Easy
**Topic:** Two Pointers, String

## Problem

A phrase is a palindrome if, after lowercasing and removing all non-alphanumeric characters, it reads the same forward and backward. Return whether `s` is one.

## The Key Insight

Normalize first, then compare. Lowercase the string, keep only `isalnum()` characters, and check the cleaned sequence against its reverse.

## Approach (your solution)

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

## Pattern to Remember

**Two pointers from both ends** for symmetric checks. Normalize-then-compare is the quick version.

## Edge Cases Handled

- String with no alphanumerics (`" "`) → empty list, which is a palindrome → `True`.
- Digits count as alphanumeric (`"0P"` → `False`).

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
