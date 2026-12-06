<!--
Title: Pow(x, n)
Difficulty: Medium
Topic: Math, Recursion
Link: https://leetcode.com/problems/powx-n/
Time: O(log n)
Space: O(log n)
Pattern: Fast exponentiation by squaring
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="50. Pow(x, n) · Medium · O(log n) time, O(log n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/powx-n/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Compute `x` raised to the power `n`, where `n` can be negative.

| Input | Output |
| :-- | :-- |
| `x = 2.0`, `n = 10` | `1024.0` |
| `x = 2.0`, `n = -2` | `0.25` |

## The idea

> [!TIP]
> xⁿ = (x²)^(n/2), with one extra x when n is odd. Each step halves n, so it takes about log n multiplications.

Multiplying `x` by itself `n` times is O(n), too slow for `n` up to 2³¹. Squaring the base and halving the exponent reaches the answer in O(log n) steps. A negative exponent becomes a positive one with base `1 / x`.

## The code

```c
double myPow(double x, long n) {
    if(n==0)
        return 1;
    if (n < 0) {
        x = 1 / x;
        n = -n;
    }
    if (n % 2 == 0)
        return myPow(x * x, n / 2);
    else
        return x * myPow(x * x, n / 2);
}
```

- `n` is `long`, so `-n` doesn't overflow when `n = INT_MIN`.
- Even `n`: `myPow(x * x, n / 2)`. Odd `n`: one extra factor of `x`.
- Base case `n == 0` → `1`.

## Complexity

- **Time:** O(log n)
- **Space:** O(log n)

## Pattern to remember

> [!IMPORTANT]
> **Exponentiation by squaring.** Also used for modular power and matrix power (fast Fibonacci).

## Edge cases

- `n = 0` → `1`.
- Negative `n` → invert the base.
- `n = INT_MIN` → safe because of `long`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
