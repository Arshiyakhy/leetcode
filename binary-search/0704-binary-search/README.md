<!--
Title: Binary Search
Difficulty: Easy
Topic: Binary Search
Link: https://leetcode.com/problems/binary-search/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="704. Binary Search · Easy · O(log n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/binary-search/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given a sorted array and a `target`, return its index or `-1`. Must be O(log n).

## The idea

> [!TIP]
> Look at the middle. If it is too small the answer can only be to the right, otherwise to the left. Each step throws away half.

Compare with the middle element and throw away the half that can't contain the target. Each step halves the search space.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 704. Binary Search" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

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

## Also in C

```c
int search(int* nums, int numsSize, int target) {
    int low = 0;
    int high = numsSize -1;
    while(low<=high){
        int mid = low +(high-low) / 2;
        if(nums[mid]==target)   return mid;
        else if(nums[mid]<target)   low = mid +1;
        else high = mid -1;
    }
    return -1;
}
```

- Same loop. `low + (high - low) / 2` instead of `(low + high) / 2` avoids integer overflow when the indices are large, which matters in C but not in Python.

Accepted on LeetCode in 0 ms.

## Complexity

- **Time:** O(log n).
- **Space:** O(1).

## Pattern to remember

> [!IMPORTANT]
> **Classic binary search template** (inclusive bounds, `<=`, `mid ± 1`). Every other binary-search problem is a variation of these lines.

## Edge cases

- Single element.
- Target smaller/larger than everything → loop ends with `low > high` → `-1`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
