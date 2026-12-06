# 49. Group Anagrams

**Link:** https://leetcode.com/problems/group-anagrams/
**Difficulty:** Medium
**Topic:** Hash Map, String, Counting

## Problem

Given an array of strings `strs`, group the anagrams together (any order).

## The Key Insight

All anagrams share the same **letter-count signature**. Turn each word into a 26-length count vector, make it hashable with `tuple(...)`, and use it as a dictionary key — every anagram lands in the same bucket.

## Approach (your solution)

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

## Pattern to Remember

**Canonical key for grouping.** When items are "equivalent" under some transformation, compute a canonical form and group by it in a hash map. `"".join(sorted(s))` is the simpler alternative key.

## Edge Cases Handled

- Empty string `""` → signature of all zeros; forms its own group.
- LeetCode accepts `dict_values` directly; wrap in `list(...)` if you need a real list.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
