<!--
Title: Can Make Arithmetic Progression From Sequence
Difficulty: Easy
Topic: Array, Sorting
Link: https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence/
Time: O(n log n)
Space: O(1)
Pattern: Sort, then check equal gaps
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="1502. Can Make Arithmetic Progression From Sequence · Easy · O(n log n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return whether the numbers can be rearranged so that every pair of neighbours has the same difference.

| Input | Output |
| :-- | :-- |
| `arr = [3, 5, 1]` | `true` (1, 3, 5) |
| `arr = [1, 2, 4]` | `false` |

## The idea

> [!TIP]
> An arithmetic progression is sorted, so sort first and check that every gap equals the first one.

If any arrangement works, the sorted order works too, because an arithmetic progression is monotonic. So the question becomes: are all neighbouring gaps in sorted order equal?

## The code

```python
class Solution(object):
    def canMakeArithmeticProgression(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        arr.sort()
        m = abs(arr[0] - arr[1])
        for i in range(len(arr) - 1):
            if abs(arr[i] - arr[i + 1]) != m:
                return False
        return True
```

- `m` is the first gap; every other gap must match it.
- `abs` isn't needed after sorting (gaps are never negative), but it doesn't hurt.
- O(n) follow-up: use min, max and a set: the step must be `(max − min) / (n − 1)`.

## Complexity

- **Time:** O(n log n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Sort to expose structure.** Many "can it be rearranged into…" questions reduce to checking the sorted order.

## Edge cases

- Two elements → always `True`.
- Repeated equal values → gap 0, valid only if every value is equal.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
