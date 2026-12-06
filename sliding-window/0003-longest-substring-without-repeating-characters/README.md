# 3. Longest Substring Without Repeating Characters

**Link:** https://leetcode.com/problems/longest-substring-without-repeating-characters/
**Difficulty:** Medium
**Topic:** Sliding Window, Hash Set

## Problem

Find the length of the longest substring of `s` with no repeated characters.

## The Key Insight

Keep a window `[left, right]` that always contains unique characters. Grow it with `right`; when the new character is already inside, shrink from `left` until it isn't.

## Approach (your solution)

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

## Pattern to Remember

**Variable-size sliding window**: expand right, shrink left while the window is invalid. Optimization: store last-seen index in a dict and jump `left` directly.

## Edge Cases Handled

- Empty string → `0`.
- All same chars → window never exceeds 1.
- `"pwwkew"`: answer is `"wke"` (substring, not subsequence).

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
