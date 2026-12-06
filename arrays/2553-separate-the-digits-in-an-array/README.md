<!--
Title: Separate the Digits in an Array
Difficulty: Easy
Topic: Array, Simulation
Link: https://leetcode.com/problems/separate-the-digits-in-an-array/
Time: O(D)
Space: O(D)
Pattern: Flatten digits with a nested comprehension
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="2553. Separate the Digits in an Array · Easy · O(D) time, O(D) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/separate-the-digits-in-an-array/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given an array of positive integers, return the digits of every number, in order, as one flat list.

| Input | Output |
| :-- | :-- |
| `nums = [13, 25, 83, 77]` | `[1, 3, 2, 5, 8, 3, 7, 7]` |
| `nums = [7, 1, 3, 9]` | `[7, 1, 3, 9]` |

## The idea

> [!TIP]
> Turn each number into a string, and every character is one digit, already in the right order.

`str(n)` lists the digits from left to right, which is exactly the order the output needs. A nested comprehension reads like two loops: for each number, for each digit in it.

## The code

```python
class Solution(object):
    def separateDigits(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        return [int(d) for n in nums for d in str(n)]
```

- `for n in nums for d in str(n)` is the outer loop first, then the inner loop, the same order as writing them nested.
- `int(d)` turns each character back into a digit.

## Complexity

- **Time:** O(D)
- **Space:** O(D)

## Pattern to remember

> [!IMPORTANT]
> **Nested comprehension = flattened double loop.** The order of the `for` clauses matches nested `for` statements.

## Edge cases

- Single-digit numbers pass through unchanged.
- `D` is the total number of digits across all numbers.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
