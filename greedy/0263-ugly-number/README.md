<!--
Title: Ugly Number
Difficulty: Easy
Topic: Math
Link: https://leetcode.com/problems/ugly-number/
Time: O(log n)
Space: O(1)
Pattern: Strip factors 2, 3 and 5
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="263. Ugly Number · Easy · O(log n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/ugly-number/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

An ugly number is a positive integer whose only prime factors are 2, 3 and 5. Return whether `n` is ugly.

| Input | Output |
| :-- | :-- |
| `n = 6` | `true` |
| `n = 1` | `true` |
| `n = 14` | `false` (has 7) |

## The idea

> [!TIP]
> Divide out every 2, 3 and 5. If 1 is left, there were no other prime factors.

Whatever remains after removing all allowed factors is the product of the other primes. It's 1 only if there weren't any.

## The code

```python
class Solution(object):
    def isUgly(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n <= 0:
            return False
        for p in [2, 3, 5]:
            while n % p == 0:
                n = n // p
        return n == 1
```

- `n <= 0` → `False` (0 would loop forever).
- The order of 2, 3, 5 doesn't matter.

## Complexity

- **Time:** O(log n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Factor stripping.** Same idea as Power of Two/Three/Four, with several factors.

## Edge cases

- `n = 1` → `True` (no prime factors at all).

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
