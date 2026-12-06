<!--
Title: Concatenation of Array
Difficulty: Easy
Topic: Array, Simulation
Link: https://leetcode.com/problems/concatenation-of-array/
Time: O(n)
Space: O(n)
Pattern: Build the output by repeating the input
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="1929. Concatenation of Array · Easy · O(n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/concatenation-of-array/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return an array `ans` of length `2n` where `ans[i] = nums[i]` and `ans[i + n] = nums[i]`: the array followed by itself.

| Input | Output |
| :-- | :-- |
| `nums = [1, 2, 1]` | `[1, 2, 1, 1, 2, 1]` |

## The idea

> [!TIP]
> Walk the array twice and append every element each time.

The output is just two copies in a row. Looping twice keeps the order; in Python `nums + nums` or `nums * 2` does the same in one expression.

## The code

```python
class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        array = []
        for i in range(2):
            for n in nums:
                array.append(n)
        return array
```

- The outer loop runs twice; the inner loop appends every element.
- One-liner: `return nums * 2`.

## Complexity

- **Time:** O(n)
- **Space:** O(n)

## Pattern to remember

> [!IMPORTANT]
> **Simulation warm-up.** When the output is fully described, build it directly; no trick needed.

## Edge cases

- Single element → two copies.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
