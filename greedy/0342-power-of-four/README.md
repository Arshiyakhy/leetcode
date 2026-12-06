<!--
Title: Power of Four
Difficulty: Easy
Topic: Math, Recursion, Bit Manipulation
Link: https://leetcode.com/problems/power-of-four/
Time: O(log n)
Space: O(1)
Pattern: Divide by 4 until you can't
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="342. Power of Four · Easy · O(log n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/power-of-four/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return whether `n` is a power of 4 (`n == 4^x` for some integer `x ≥ 0`).

| Input | Output |
| :-- | :-- |
| `n = 64` | `true` |
| `n = 0` | `false` |
| `n = 17` | `false` |

## The idea

> [!TIP]
> Keep dividing by 4 while it divides evenly. A power of 4 ends at exactly 1.

A power of 4 has no prime factors other than those of 4. Stripping every factor of 4 leaves 1 only if nothing else was there. Zero and negatives are never powers, and `0 % 4 == 0` would loop forever, so they're rejected first.

## The code

```python
class Solution(object):
    def isPowerOfFour(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n <= 0:
            return False
        while n % 4 == 0:
            n = n // 4
        return n == 1
```

- `n <= 0` → `False` up front (this also prevents an infinite loop on 0).
- The loop runs about log4(n) times.
- Bit trick: a power of two (`n & (n - 1) == 0`) whose single 1 bit sits at an even position: `n & 0x55555555 != 0`.

## Complexity

- **Time:** O(log n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Strip a factor until it's gone.** The same loop checks Ugly Number and powers of any base.

## Edge cases

- `n = 1` → `True` (4⁰).
- `n = 0` or negative → `False`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
