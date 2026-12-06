<!--
Title: Sqrt(x)
Difficulty: Easy
Topic: Math, Binary Search
Link: https://leetcode.com/problems/sqrtx/
Time: O(1)
Space: O(1)
Pattern: Integer square root
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="69. Sqrt(x) · Easy · O(1) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/sqrtx/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return the square root of a non-negative integer `x`, rounded down, without using a built-in exponent function or operator.

| Input | Output |
| :-- | :-- |
| `x = 4` | `2` |
| `x = 8` | `2` (2.828… rounded down) |

## The idea

> [!TIP]
> The answer is the largest k with k·k ≤ x. Binary search on k finds it in O(log x) without floating point.

Your accepted version uses `math.sqrt`, which is fast but sidesteps what the problem is testing. The intended solution binary-searches `k` in `[0, x]`: if `mid * mid <= x` the answer is `mid` or larger, otherwise it's smaller.

## The code

```python
class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """
        return int(floor(sqrt(abs(x))))
```

- `floor(sqrt(x))` works for every input in range, but floating point can be off by one for very large integers (beyond about 2⁵²).
- Interview version:

```python
lo, hi = 0, x
while lo <= hi:
    mid = (lo + hi) // 2
    if mid * mid <= x:
        lo = mid + 1
    else:
        hi = mid - 1
return hi
```

## Complexity

- **Time:** O(1)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Binary search on the answer.** When you need the largest value that satisfies a monotonic condition, search the value range itself.

## Edge cases

- `x = 0` → `0`, `x = 1` → `1`.
- Perfect squares land exactly.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
