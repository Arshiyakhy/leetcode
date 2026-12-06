# 15. 3Sum

**Link:** https://leetcode.com/problems/3sum/
**Difficulty:** Medium
**Topic:** Two Pointers, Sorting

## Problem

Return all unique triplets `[a, b, c]` in `nums` with `a + b + c == 0`. No duplicate triplets.

## The Key Insight

Sort, then fix one number `nums[i]` and solve **Two Sum II** on the rest with two pointers, looking for a pair summing to `-nums[i]`. Sorting also makes duplicates adjacent, so they're easy to skip.

## Approach (your solution)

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

## Pattern to Remember

**k-Sum = sort + fix (k−2) elements + two pointers.** Duplicate handling: skip equal neighbors after sorting.

## Edge Cases Handled

- All zeros `[0, 0, 0]` → exactly one triplet thanks to the duplicate skips.
- No solution → empty list.
- Possible optimization: `break` once `nums[i] > 0` (nothing after can sum to 0).

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
