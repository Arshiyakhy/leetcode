<!--
Title: Merge Intervals
Difficulty: Medium
Topic: Intervals, Sorting
Link: https://leetcode.com/problems/merge-intervals/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="56. Merge Intervals · Medium · O(n log n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/merge-intervals/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Merge all overlapping intervals and return the non-overlapping result.

## The idea

> [!TIP]
> After sorting by start, an interval overlaps the last merged one exactly when start ≤ last end. Then just extend the end.

After sorting by start, any interval that overlaps the merged set can only overlap the **last** merged interval. So one pass comparing against `result[-1]` is enough.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 56. Merge Intervals" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        result = [intervals[0]]
        for start, end in intervals[1:]:
            last = result[-1]
            if start <= last[1]:
                last[1] = max(last[1], end)
            else:
                result.append([start, end])
        return result
```

- Sort by start.
- Seed `result` with the first interval.
- For each next interval: if `start <= last end`, extend `last[1]` to `max(last[1], end)`; else append a new interval.

## Complexity

- **Time:** O(n log n) — dominated by the sort.
- **Space:** O(n) for the output.

## Pattern to remember

> [!IMPORTANT]
> **Sort intervals by start, then sweep.** Same skeleton as Insert Interval, Non-overlapping Intervals, Meeting Rooms.

## Edge cases

- Touching intervals (`[1,4]`, `[4,5]`) count as overlapping because of `<=`.
- Fully contained interval (`[2,3]` in `[1,4]`) → `max` keeps the bigger end.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
