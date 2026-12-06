# 11. Container With Most Water

**Link:** https://leetcode.com/problems/container-with-most-water/
**Difficulty:** Medium
**Topic:** Two Pointers, Greedy

## Problem

Given heights of vertical lines, pick two that, together with the x-axis, hold the most water. Return that max area.

## The Key Insight

Area = `min(h[l], h[r]) * (r - l)`. Start with the widest container. Moving the **taller** line inward can never help (width shrinks and height is still capped by the shorter line), so always move the **shorter** one.

## Approach (your solution)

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

## Pattern to Remember

**Greedy two pointers: discard the side that can't improve the answer.** Brute force is O(n²) over all pairs.

## Edge Cases Handled

- Equal heights → moving either pointer is fine.
- Two lines → one area computed.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
