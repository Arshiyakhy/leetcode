<!--
Title: Rotate Function
Difficulty: Medium
Topic: Array, Math, Dynamic Programming
Link: https://leetcode.com/problems/rotate-function/
Time: O(n)
Space: O(1)
Pattern: Derive F(k) from F(k − 1)
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="396. Rotate Function · Medium · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/rotate-function/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

`F(k) = 0·arr[0] + 1·arr[1] + … + (n−1)·arr[n−1]` where `arr` is `nums` rotated right by `k`. Return the largest `F(k)`.

| Input | Output |
| :-- | :-- |
| `nums = [4, 3, 2, 6]` | `26` |

## The idea

> [!TIP]
> Rotating once adds the whole sum (every element's weight grows by 1) and takes n · (the element that wraps from last to first) back out: F(k) = F(k−1) + sum − n · nums[n−k].

Computing each `F(k)` from scratch is O(n²). After one rotation every element's coefficient goes up by 1, which adds `sum`, except the element that wraps around: it jumps from weight `n − 1` to 0, so subtract `n` times it.

## The code

```c
int maxRotateFunction(int* nums, int numsSize) {
    int n = numsSize;
    int sum = 0, f0 = 0;

    for (int i = 0; i < n; i++) {
        sum += nums[i];
        f0  += i * nums[i];   // F(0)
    }

    int max = f0, fk = f0;
    for (int k = 1; k < n; k++) {
        fk = fk + sum - n * nums[n - k];
        if (fk > max) max = fk;
    }
    return max;
}
```

- First loop computes `sum` and `F(0)`.
- `fk = fk + sum - n * nums[n - k]` steps to the next rotation in O(1).
- `nums[n - k]` is the element that moves from the end to the front on rotation `k`.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Recurrence between neighbouring answers.** When each candidate is a small change from the previous one, update instead of recomputing.

## Edge cases

- One element → `F(0) = 0`.
- Negative values work the same way.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
