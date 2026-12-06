<!--
Title: Next Permutation
Difficulty: Medium
Topic: Array, Two Pointers
Link: https://leetcode.com/problems/next-permutation/
Time: O(n)
Space: O(1)
Pattern: Pivot, swap, reverse the suffix
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="31. Next Permutation · Medium · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/next-permutation/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Rearrange `nums` in place into the next greater permutation in lexicographic order. If it's already the largest, wrap around to the smallest (sorted ascending).

| Input | Output |
| :-- | :-- |
| `nums = [1, 2, 3]` | `[1, 3, 2]` |
| `nums = [3, 2, 1]` | `[1, 2, 3]` |
| `nums = [1, 1, 5]` | `[1, 5, 1]` |

## The idea

> [!TIP]
> Find the rightmost i with nums[i] < nums[i + 1]. Swap it with the smallest larger value to its right, then reverse everything after i.

The suffix after `i` is in descending order, so it's already the largest arrangement of those values. To get the next permutation, bump `nums[i]` up by the smallest possible amount (the rightmost value bigger than it), then make the suffix as small as possible by reversing it to ascending order.

## The code

```python
class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1:] = reversed(nums[i + 1:])
```

- Step 1: scan from the right while `nums[i] >= nums[i + 1]`.
- Step 2: if `i >= 0`, find `j` from the right with `nums[j] > nums[i]` and swap.
- Step 3: reverse `nums[i + 1:]`. When `i == -1` this reverses the whole array, which handles the wrap-around.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Lexicographic next: rightmost ascent, minimal bump, reset the suffix.** Worth memorising; it comes up in permutation and digit problems.

## Edge cases

- Fully descending → whole array reversed.
- Duplicates (`[1, 1, 5]`) → the `>=` and `<=` comparisons skip equal values correctly.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
