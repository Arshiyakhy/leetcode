# 128. Longest Consecutive Sequence

**Link:** https://leetcode.com/problems/longest-consecutive-sequence/
**Difficulty:** Medium
**Topic:** Hash Set

## Problem

Given an unsorted array `nums`, return the length of the longest run of consecutive integers. Must run in O(n).

## The Key Insight

Sorting would be O(n log n). Instead, put everything in a set and only start counting from numbers that are the **start of a sequence** — i.e. `num - 1` is not in the set. Each sequence is then walked exactly once.

## Approach (your solution)

```python
class Solution(object):
    def longestConsecutive(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        numSet = set(nums)
        longest = 0

        for num in numSet:
            if (num - 1) not in numSet:
                length = 1
                while (num + length) in numSet:
                    length += 1
                longest = max(length, longest)
        return longest
```

- `numSet = set(nums)` for O(1) lookups (also removes duplicates).
- For each `num`, if `num - 1` exists it's not a start — skip it.
- From a start, extend while `num + length` is in the set.
- Track the max length.

## Complexity

- **Time:** O(n) — although there's a nested `while`, each number is visited by it at most once overall, since we only expand from sequence starts.
- **Space:** O(n) — the set.

## Pattern to Remember

**"Only start from the beginning" trick** to keep a nested loop linear. Same idea shows up in amortized analysis of sliding windows.

## Edge Cases Handled

- Empty array → `0`.
- Duplicates → the set removes them, so they don't break or double-count runs.
- Iterating over `numSet` (not `nums`) avoids re-checking duplicates.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
