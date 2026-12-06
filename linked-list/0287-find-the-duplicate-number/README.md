<!--
Title: Find the Duplicate Number
Difficulty: Medium
Topic: Array, Two Pointers, Binary Search, Floyd's Cycle Detection
Link: https://leetcode.com/problems/find-the-duplicate-number/
Time: O(n)
Space: O(1)
Pattern: Floyd's cycle detection on indices
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="287. Find the Duplicate Number · Medium · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/find-the-duplicate-number/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

`nums` has `n + 1` integers in `[1, n]`, so at least one repeats. Return the repeated number without modifying the array, using O(1) extra space.

| Input | Output |
| :-- | :-- |
| `nums = [1, 3, 4, 2, 2]` | `2` |
| `nums = [3, 1, 3, 4, 2]` | `3` |

## The idea

> [!TIP]
> Treat i → nums[i] as a 'next' pointer. A duplicate value means two indices point to the same node, which creates a cycle, and the cycle's entrance is the duplicate.

Index 0 is never pointed to (values are ≥ 1), so following `nums` from 0 is a path that eventually loops. Two different indices sharing a value means the node with that value has two incoming edges, and that's exactly where the loop begins. Floyd's algorithm finds a loop's start in O(1) space.

## The code

```c
int findDuplicate(int* nums, int numsSize) {
    int slow = nums[0];
    int fast = nums[0];
    do {
        slow = nums[slow];
        fast = nums[nums[fast]];
    } while (slow != fast);
    int entry = nums[0];
    while (entry != slow) {
        entry = nums[entry];
        slow  = nums[slow];
    }
    return entry;
}
```

- Phase 1: `slow = nums[slow]`, `fast = nums[nums[fast]]` until they meet inside the cycle.
- Phase 2: start `entry` at the beginning; move `entry` and `slow` one step at a time. They meet at the cycle's entrance, which is the duplicate.
- Starting both at `nums[0]` instead of 0 just shifts everything one step; it still works.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Array as a linked list.** When values are valid indices, `i → nums[i]` is a functional graph, and Linked List Cycle II's algorithm applies directly.

## Edge cases

- The duplicate may appear more than twice; there's still one cycle entrance.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
