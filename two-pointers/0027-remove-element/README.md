<!--
Title: Remove Element
Difficulty: Easy
Topic: Array, Two Pointers
Link: https://leetcode.com/problems/remove-element/
Time: O(n)
Space: O(1)
Pattern: Write pointer keeps the survivors
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="27. Remove Element · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/remove-element/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Remove every occurrence of `val` from `nums` in place. Return `k`, the number of remaining elements; the first `k` slots must hold them.

| Input | Output |
| :-- | :-- |
| `nums = [3, 2, 2, 3]`, `val = 3` | `2`, nums starts with `[2, 2]` |

## The idea

> [!TIP]
> Copy every element that isn't val to position k, then move k forward. Whatever is after k doesn't matter.

`k` always points to the next free slot in the "kept" part of the array, so the first `k` elements are exactly the survivors, in order.

## The code

```python
class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k
```

- Reading index `i` is always ≥ `k`, so writing to `k` never overwrites something unread.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Read / write pointers for in-place filtering** (also Move Zeroes, Remove Duplicates).

## Edge cases

- Every element equals `val` → `k = 0`.
- No element equals `val` → each element is copied onto itself.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
