# 704. Binary Search

**Link:** https://leetcode.com/problems/binary-search/
**Difficulty:** Easy
**Topic:** Binary Search

## Problem

Given a sorted array and a `target`, return its index or `-1`. Must be O(log n).

## The Key Insight

Compare with the middle element and throw away the half that can't contain the target. Each step halves the search space.

## Approach (your solution)

```python
class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        low = 0
        high = len(nums) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return -1
```

- Inclusive bounds `low`, `high`, loop while `low <= high`.
- `mid = low + (high - low) // 2` — avoids overflow in languages with fixed-size ints (habit worth keeping).
- Found → return; too small → search right; too big → search left.

## Complexity

- **Time:** O(log n).
- **Space:** O(1).

## Pattern to Remember

**Classic binary search template** (inclusive bounds, `<=`, `mid ± 1`). Every other binary-search problem is a variation of these lines.

## Edge Cases Handled

- Single element.
- Target smaller/larger than everything → loop ends with `low > high` → `-1`.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
