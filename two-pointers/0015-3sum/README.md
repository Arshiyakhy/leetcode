<!--
Title: 3Sum
Difficulty: Medium
Topic: Two Pointers, Sorting
Link: https://leetcode.com/problems/3sum/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="15. 3Sum · Medium · O(n²) time, O(1) extra space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/3sum/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return all unique triplets `[a, b, c]` in `nums` with `a + b + c == 0`. No duplicate triplets.

## The idea

> [!TIP]
> Sort first. Fix nums[i], then find pairs that sum to -nums[i] with left/right pointers. Skip equal values to avoid duplicates.

Sort, then fix one number `nums[i]` and solve **Two Sum II** on the rest with two pointers, looking for a pair summing to `-nums[i]`. Sorting also makes duplicates adjacent, so they're easy to skip.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 15. 3Sum" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            right = len(nums) - 1
            left = i + 1
            while left < right:
                if nums[i] == -(nums[left] + nums[right]):
                    result.append([nums[i], nums[left], nums[right]])
                    right -= 1
                    left += 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif nums[i] > -(nums[left] + nums[right]):
                    right -= 1
                else:
                    left += 1
        return result
```

- Sort `nums`.
- Skip `i` if `nums[i] == nums[i-1]` (same first element → same triplets).
- Two pointers `left = i + 1`, `right = end`:
  - match → record, move both, then skip duplicate values on both sides;
  - sum too big → `right -= 1`; too small → `left += 1`.

## Complexity

- **Time:** O(n²) — O(n log n) sort plus an O(n) two-pointer scan for each `i`.
- **Space:** O(1) extra (ignoring the output and sort's internal space).

## Pattern to remember

> [!IMPORTANT]
> **k-Sum = sort + fix (k−2) elements + two pointers.** Duplicate handling: skip equal neighbors after sorting.

## Edge cases

- All zeros `[0, 0, 0]` → exactly one triplet thanks to the duplicate skips.
- No solution → empty list.
- Possible optimization: `break` once `nums[i] > 0` (nothing after can sum to 0).

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
