<!--
Title: Container With Most Water
Difficulty: Medium
Topic: Two Pointers, Greedy
Link: https://leetcode.com/problems/container-with-most-water/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="11. Container With Most Water · Medium · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/container-with-most-water/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given heights of vertical lines, pick two that, together with the x-axis, hold the most water. Return that max area.

## The idea

> [!TIP]
> Start with the widest container. The shorter wall limits the area, so moving it is the only move that can ever help.

Area = `min(h[l], h[r]) * (r - l)`. Start with the widest container. Moving the **taller** line inward can never help (width shrinks and height is still capped by the shorter line), so always move the **shorter** one.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 11. Container With Most Water" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        max_area = 0
        max_height = 0
        while left < right:
            max_height = min(height[left], height[right])
            if max_height * (right - left) > max_area:
                max_area = max_height * (right - left)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_area
```

- `left = 0`, `right = n - 1`.
- Compute the area with the shorter of the two heights; keep the max.
- Move whichever pointer points at the shorter line.

## Complexity

- **Time:** O(n).
- **Space:** O(1).

## Pattern to remember

> [!IMPORTANT]
> **Greedy two pointers: discard the side that can't improve the answer.** Brute force is O(n²) over all pairs.

## Edge cases

- Equal heights → moving either pointer is fine.
- Two lines → one area computed.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
