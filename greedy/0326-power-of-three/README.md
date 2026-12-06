<!--
Title: Power of Three
Difficulty: Easy
Topic: Math, Recursion
Link: https://leetcode.com/problems/power-of-three/
Time: O(log n)
Space: O(1)
Pattern: Divide by 3 until you can't
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="326. Power of Three · Easy · O(log n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/power-of-three/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return whether `n` is a power of 3 (`n == 3^x` for some integer `x ≥ 0`).

| Input | Output |
| :-- | :-- |
| `n = 27` | `true` |
| `n = 0` | `false` |
| `n = 10` | `false` |

## The idea

> [!TIP]
> Keep dividing by 3 while it divides evenly. A power of 3 ends at exactly 1.

A power of 3 has no prime factors other than those of 3. Stripping every factor of 3 leaves 1 only if nothing else was there. Zero and negatives are never powers, and `0 % 3 == 0` would loop forever, so they're rejected first.

## The code

```python
class Solution(object):
    def isPowerOfThree(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n <= 0:
            return False
        while n % 3 == 0:
            n = n // 3
        return n == 1
```

- `n <= 0` → `False` up front (this also prevents an infinite loop on 0).
- The loop runs about log3(n) times.
- No-loop trick: `n > 0 and 1162261467 % n == 0`, because 3¹⁹ = 1162261467 is the largest power of three in a 32-bit int and its only divisors are powers of three.

## Complexity

- **Time:** O(log n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Strip a factor until it's gone.** The same loop checks Ugly Number and powers of any base.

## Edge cases

- `n = 1` → `True` (3⁰).
- `n = 0` or negative → `False`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
