# 167. Two Sum II - Input Array Is Sorted

**Link:** https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/
**Difficulty:** Medium
**Topic:** Two Pointers, Array

## Problem

Given a 1-indexed **sorted** array, find two numbers that add to `target` and return their indices (1-indexed). Use only O(1) extra space.

## The Key Insight

Because the array is sorted, the sum tells you which way to move: too small → move `left` right (bigger number); too big → move `right` left (smaller number). No hash map needed.

## Approach (your solution)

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

## Pattern to Remember

**Sorted input → two pointers from both ends.** Same move is the inner loop of 3Sum.

## Edge Cases Handled

- Negative numbers work the same way.
- 1-indexed output — easy to forget the `+ 1`.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
