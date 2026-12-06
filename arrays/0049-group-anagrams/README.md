<!--
Title: Group Anagrams
Difficulty: Medium
Topic: Hash Map, String, Counting
Link: https://leetcode.com/problems/group-anagrams/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="49. Group Anagrams · Medium · O(n · m) time, O(n · m) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/group-anagrams/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given an array of strings `strs`, group the anagrams together (any order).

## The idea

> [!TIP]
> Anagrams have identical letter counts. Use the 26-slot count tuple as a hash map key and every anagram lands in the same bucket.

All anagrams share the same **letter-count signature**. Turn each word into a 26-length count vector, make it hashable with `tuple(...)`, and use it as a dictionary key — every anagram lands in the same bucket.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 49. Group Anagrams" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] += 1
            res[tuple(count)].append(s)
        return res.values()
```

- `defaultdict(list)` maps signature → list of words.
- For each word, build `count[0..25]` (`ord(c) - ord('a')` maps `a..z` to `0..25`).
- `tuple(count)` is the key (lists aren't hashable).
- Return the dictionary's values.

## Complexity

- **Time:** O(n · m) — `n` words of average length `m`; building each signature is O(m) (vs O(m log m) for a sorted-string key).
- **Space:** O(n · m) — every word is stored once in the groups.

## Pattern to remember

> [!IMPORTANT]
> **Canonical key for grouping.** When items are "equivalent" under some transformation, compute a canonical form and group by it in a hash map. `"".join(sorted(s))` is the simpler alternative key.

## Edge cases

- Empty string `""` → signature of all zeros; forms its own group.
- LeetCode accepts `dict_values` directly; wrap in `list(...)` if you need a real list.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
