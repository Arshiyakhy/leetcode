<!--
Title: Longest Substring Without Repeating Characters
Difficulty: Medium
Topic: Sliding Window, Hash Set
Link: https://leetcode.com/problems/longest-substring-without-repeating-characters/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="3. Longest Substring Without Repeating Characters · Medium · O(n) time, O(min(n, Σ)) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/longest-substring-without-repeating-characters/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Find the length of the longest substring of `s` with no repeated characters.

## The idea

> [!TIP]
> Keep a window with no repeats. Grow it with right; when the new character is already inside, shrink from the left until it isn't.

Keep a window `[left, right]` that always contains unique characters. Grow it with `right`; when the new character is already inside, shrink from `left` until it isn't.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 3. Longest Substring Without Repeating Characters" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution(object):
    def lengthOfLongestSubstring(self, s):
        """
        :type s: str
        :rtype: int
        """
        seen = set()
        left = 0
        max_length = 0
        for right in range(len(s)):
            while s[right] in seen:
                seen.remove(s[left])
                left += 1
            seen.add(s[right])
            current_window_size = right - left + 1
            max_length = max(max_length, current_window_size)
        return max_length
```

- `seen` holds the characters currently in the window.
- For each `right`: while `s[right]` is a duplicate, remove `s[left]` and advance `left`.
- Add `s[right]`, update `max_length` with `right - left + 1`.

## Complexity

- **Time:** O(n) — each character is added once and removed at most once.
- **Space:** O(min(n, alphabet size)).

## Pattern to remember

> [!IMPORTANT]
> **Variable-size sliding window**: expand right, shrink left while the window is invalid. Optimization: store last-seen index in a dict and jump `left` directly.

## Edge cases

- Empty string → `0`.
- All same chars → window never exceeds 1.
- `"pwwkew"`: answer is `"wke"` (substring, not subsequence).

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
