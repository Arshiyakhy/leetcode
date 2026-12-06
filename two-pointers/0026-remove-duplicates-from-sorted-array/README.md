<!--
Title: Remove Duplicates from Sorted Array
Difficulty: Easy
Topic: Array, Two Pointers
Link: https://leetcode.com/problems/remove-duplicates-from-sorted-array/
Time: O(n)
Space: O(1)
Pattern: Write when the value changes
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="26. Remove Duplicates from Sorted Array · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/remove-duplicates-from-sorted-array/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Remove duplicates in place from a sorted array so each value appears once. Return `k`, the number of unique values, with them in the first `k` slots.

| Input | Output |
| :-- | :-- |
| `nums = [0,0,1,1,1,2,2,3,3,4]` | `5`, nums starts with `[0, 1, 2, 3, 4]` |

## The idea

> [!TIP]
> In a sorted array, a new value is one that differs from the element before it. Write each new value at l.

Sorting puts equal values next to each other, so `nums[r] != nums[r - 1]` means `r` starts a new value. `l` counts unique values written so far; the first element is always kept, so `l` starts at 1.

## The code

```python
class Solution(object):
    def removeDuplicates(self, nums):
        """
        :type nums: List[int]
        :rtype: int
        """
        l = 1
        for r in range(1, len(nums)):
            if nums[r] != nums[r - 1]:
                nums[l] = nums[r]
                l += 1
        return l
```

- Comparing with `nums[r - 1]` (the original neighbour) is safe because `l <= r` always.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Sorted input → duplicates are adjacent.** Compare with the neighbour instead of using a set.

## Edge cases

- One element → `1`.
- All equal → `1`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
