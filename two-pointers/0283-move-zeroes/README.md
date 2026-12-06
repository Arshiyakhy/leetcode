<!--
Title: Move Zeroes
Difficulty: Easy
Topic: Array, Two Pointers
Link: https://leetcode.com/problems/move-zeroes/
Time: O(n)
Space: O(1)
Pattern: Slow writer, fast reader
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="283. Move Zeroes · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/move-zeroes/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Move every `0` to the end of `nums`, in place, keeping the order of the non-zero elements.

| Input | Output |
| :-- | :-- |
| `nums = [0, 1, 0, 3, 12]` | `[1, 3, 12, 0, 0]` |

## The idea

> [!TIP]
> `slow` marks where the next non-zero belongs. Each time `fast` finds a non-zero, swap it into `slow` and move `slow` forward.

Everything before `slow` is the non-zero elements in their original order. Swapping (instead of overwriting) pushes the zeros toward the end at the same time, so no second pass is needed.

## The code

```python
class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow += 1
```

- `slow` only advances when a non-zero is placed.
- When `slow == fast` the swap is a no-op, which is fine.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Read / write pointers for in-place filtering.** The same pattern solves Remove Element and Remove Duplicates from Sorted Array.

## Edge cases

- No zeros → every swap is with itself.
- All zeros → `slow` never moves.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
