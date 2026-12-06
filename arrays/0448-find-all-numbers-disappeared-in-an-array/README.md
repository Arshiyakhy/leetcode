<!--
Title: Find All Numbers Disappeared in an Array
Difficulty: Easy
Topic: Array, Hash Table
Link: https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
Time: O(n)
Space: O(n)
Pattern: Set of seen values, check 1..n
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="448. Find All Numbers Disappeared in an Array · Easy · O(n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

`nums` has `n` values, each between 1 and `n`. Return every number in `[1, n]` that doesn't appear.

| Input | Output |
| :-- | :-- |
| `nums = [4, 3, 2, 7, 8, 2, 3, 1]` | `[5, 6]` |
| `nums = [1, 1]` | `[2]` |

## The idea

> [!TIP]
> Put the values in a set, then walk 1..n and keep whatever the set doesn't contain.

Set lookups are O(1), so checking all of `1..n` takes linear time.

## The code

```python
class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        num_set = set(nums)
        output = []
        for i in range(1, len(nums) + 1):
            if i not in num_set:
                output.append(i)
        return output
```

- `num_set = set(nums)` drops duplicates.
- Follow-up (O(1) extra space): for each value `v`, mark index `abs(v) - 1` by making it negative; indices that stay positive are the missing numbers.

## Complexity

- **Time:** O(n)
- **Space:** O(n)

## Pattern to remember

> [!IMPORTANT]
> **Values in 1..n → use the array itself as a hash map** (negate `nums[v - 1]`) when the follow-up asks for O(1) space.

## Edge cases

- Nothing missing → empty list.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
