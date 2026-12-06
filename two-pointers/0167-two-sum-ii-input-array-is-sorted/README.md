<!--
Title: Two Sum II - Input Array Is Sorted
Difficulty: Medium
Topic: Two Pointers, Array
Link: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="167. Two Sum II - Input Array Is Sorted · Medium · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given a 1-indexed **sorted** array, find two numbers that add to `target` and return their indices (1-indexed). Use only O(1) extra space.

## The idea

> [!TIP]
> In a sorted array, a sum that is too big can only shrink by moving right inward, and a sum too small can only grow by moving left.

Because the array is sorted, the sum tells you which way to move: too small → move `left` right (bigger number); too big → move `right` left (smaller number). No hash map needed.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 167. Two Sum II - Input Array Is Sorted" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution(object):
    def twoSum(self, numbers, target):
        """
        :type numbers: List[int]
        :type target: int
        :rtype: List[int]
        """
        left = 0
        right = len(numbers) - 1
        while left < right:
            current_sum = numbers[left] + numbers[right]
            if current_sum == target:
                return [left + 1, right + 1]
            elif current_sum < target:
                left += 1
            else:
                right -= 1
        return []
```

- Start `left` at the beginning and `right` at the end.
- Compare `numbers[left] + numbers[right]` to `target` and move one pointer accordingly.
- Return `[left + 1, right + 1]` because the problem is 1-indexed.

## Complexity

- **Time:** O(n) — each step moves one pointer inward.
- **Space:** O(1).

## Pattern to remember

> [!IMPORTANT]
> **Sorted input → two pointers from both ends.** Same move is the inner loop of 3Sum.

## Edge cases

- Negative numbers work the same way.
- 1-indexed output — easy to forget the `+ 1`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
