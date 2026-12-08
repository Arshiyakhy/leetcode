<!--
Title: Valid Anagram
Difficulty: Easy
Topic: Hash Map, String, Counting
Link: https://leetcode.com/problems/valid-anagram/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="242. Valid Anagram · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/valid-anagram/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="solution.cpp"><b>solution.cpp</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given two strings `s` and `t`, return `true` if `t` is an anagram of `s` (same letters, same counts, any order).

## The idea

> [!TIP]
> Count every letter of s up and every letter of t down. They are anagrams only if every count ends at zero.

Two strings are anagrams exactly when every character appears the same number of times in both. So instead of sorting, count: add `+1` for each char of `s`, `-1` for each char of `t`, and check every count ends at `0`.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 242. Valid Anagram" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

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

## Also in C++

```cpp
class Solution {
public:
    bool isAnagram(string s, string t) {
        if(s.size()!=t.size()) return false;
        sort(s.begin(), s.end());
        sort(t.begin(),t.end());
        return s==t;
    }
};
```

- A different approach from the Python one: **sort both strings and compare**. Simpler to write, but O(n log n) time instead of O(n).
- `s` and `t` are passed by value, so sorting them doesn't change the caller's strings.

Accepted on LeetCode in 6 ms.

## Another way I solved it

My first version: for each letter of `s`, find it in a list of `t`'s letters and remove it.

```python
class Solution(object):
    def isAnagram(self, s, t):
        if len(s) != len(t):
            return False
        t_list = list(t)

        for char in s:
            if char in t_list:
                t_list.remove(char)
            else:
                return False
        return True
```

- Correct, but `char in t_list` and `t_list.remove(char)` each scan the list, so it's **O(n²)**: 1,039 ms on LeetCode, against 11 ms for counting.
- Counting with a dict (above) does the same matching in one pass each.

Accepted on LeetCode in 1039 ms.

## Complexity

- **Time:** O(n) — one pass over each string plus one pass over the map.
- **Space:** O(k) — `k` distinct characters (at most 26 for lowercase letters, so effectively O(1)).

## Pattern to remember

> [!IMPORTANT]
> **Frequency counting with a hash map** — reach for it whenever a problem says "same characters, any order" (anagrams, permutations, ransom note). Alternatives: `sorted(s) == sorted(t)` (O(n log n)) or `Counter(s) == Counter(t)`.

## Edge cases

- Different lengths → returns `False` immediately.
- Same letters, different counts (`"aab"` vs `"abb"`) → a non-zero balance remains.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
