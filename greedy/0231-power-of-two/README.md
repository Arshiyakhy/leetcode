<!--
Title: Power of Two
Difficulty: Easy
Topic: Math, Recursion, Bit Manipulation
Link: https://leetcode.com/problems/power-of-two/
Time: O(log n)
Space: O(1)
Pattern: Divide by 2 until you can't
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="231. Power of Two · Easy · O(log n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/power-of-two/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return whether `n` is a power of 2 (`n == 2^x` for some integer `x ≥ 0`).

| Input | Output |
| :-- | :-- |
| `n = 8` | `true` |
| `n = 0` | `false` |
| `n = 5` | `false` |

## The idea

> [!TIP]
> Keep dividing by 2 while it divides evenly. A power of 2 ends at exactly 1.

A power of 2 has no prime factors other than those of 2. Stripping every factor of 2 leaves 1 only if nothing else was there. Zero and negatives are never powers, and `0 % 2 == 0` would loop forever, so they're rejected first.

## The code

```python
class Solution(object):
    def isPowerOfTwo(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n <= 0:
            return False
        while n % 2 == 0:
            n = n // 2
        return n == 1
```

- `n <= 0` → `False` up front (this also prevents an infinite loop on 0).
- The loop runs about log2(n) times.
- Bit trick: `n > 0 and n & (n - 1) == 0`, because a power of two has exactly one 1 bit.

## Complexity

- **Time:** O(log n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Strip a factor until it's gone.** The same loop checks Ugly Number and powers of any base.

## Edge cases

- `n = 1` → `True` (2⁰).
- `n = 0` or negative → `False`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
