# 56. Merge Intervals

**Link:** https://leetcode.com/problems/merge-intervals/
**Difficulty:** Medium
**Topic:** Intervals, Sorting

## Problem

Merge all overlapping intervals and return the non-overlapping result.

## The Key Insight

After sorting by start, any interval that overlaps the merged set can only overlap the **last** merged interval. So one pass comparing against `result[-1]` is enough.

## Approach (your solution)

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

## Pattern to Remember

**Sort intervals by start, then sweep.** Same skeleton as Insert Interval, Non-overlapping Intervals, Meeting Rooms.

## Edge Cases Handled

- Touching intervals (`[1,4]`, `[4,5]`) count as overlapping because of `<=`.
- Fully contained interval (`[2,3]` in `[1,4]`) → `max` keeps the bigger end.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
