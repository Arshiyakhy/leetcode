# 242. Valid Anagram

**Link:** https://leetcode.com/problems/valid-anagram/
**Difficulty:** Easy
**Topic:** Hash Map, String, Counting

## Problem

Given two strings `s` and `t`, return `true` if `t` is an anagram of `s` (same letters, same counts, any order).

## The Key Insight

Two strings are anagrams exactly when every character appears the same number of times in both. So instead of sorting, count: add `+1` for each char of `s`, `-1` for each char of `t`, and check every count ends at `0`.

## Approach (your solution)

```python
class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alphabet = {}
        if len(s) != len(t):
            return False
        for ch in s:
            alphabet[ch] = alphabet.get(ch, 0) + 1
        for ch in t:
            alphabet[ch] = alphabet.get(ch, 0) - 1
        for counts in alphabet.values():
            if counts != 0:
                return False
        return True
```

- Early exit if the lengths differ — they can't be anagrams.
- One dictionary `alphabet` acts as a running balance: `s` increments, `t` decrements.
- If any balance is non-zero at the end, some character appeared more in one string than the other.
- Using a single map (instead of two maps and comparing) saves a step and memory.

## Complexity

- **Time:** O(n) — one pass over each string plus one pass over the map.
- **Space:** O(k) — `k` distinct characters (at most 26 for lowercase letters, so effectively O(1)).

## Pattern to Remember

**Frequency counting with a hash map** — reach for it whenever a problem says "same characters, any order" (anagrams, permutations, ransom note). Alternatives: `sorted(s) == sorted(t)` (O(n log n)) or `Counter(s) == Counter(t)`.

## Edge Cases Handled

- Different lengths → returns `False` immediately.
- Same letters, different counts (`"aab"` vs `"abb"`) → a non-zero balance remains.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
