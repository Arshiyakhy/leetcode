<!--
Title: Set Matrix Zeroes
Difficulty: Medium
Topic: Matrix, Hash Set
Link: https://leetcode.com/problems/set-matrix-zeroes/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="73. Set Matrix Zeroes · Medium · O(m · n) time, O(m + n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/set-matrix-zeroes/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

If an element is `0`, set its entire row and column to `0`, in place.

## The idea

> [!TIP]
> Don't zero while scanning or new zeros spread. First record which rows and columns contain a 0, then zero them in a second pass.

Zeroing as you scan would create new zeros that wrongly spread. So split it into two passes: first **record** which rows and columns contain a zero, then **apply**.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 73. Set Matrix Zeroes" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution:
    def setZeroes(self, matrix: List[List[int]]) -> None:
        """
        Do not return anything, modify matrix in-place instead.
        """
        zero_rows = set()
        zero_cols = set()
        num_rows = len(matrix)
        num_cols = len(matrix[0])
        for r in range(num_rows):
            for c in range(num_cols):
                if matrix[r][c] == 0:
                    zero_rows.add(r)
                    zero_cols.add(c)
        for r in range(num_rows):
            for c in range(num_cols):
                if r in zero_rows or c in zero_cols:
                    matrix[r][c] = 0
```

- Pass 1: collect `zero_rows` and `zero_cols`.
- Pass 2: zero any cell whose row or column was recorded.
- Follow-up (O(1) space): use the first row and first column of the matrix itself as the markers, with one extra flag for whether row 0 itself had a zero.

## Complexity

- **Time:** O(m · n).
- **Space:** O(m + n).

## Pattern to remember

> [!IMPORTANT]
> **Record then apply** to avoid in-place updates contaminating your own scan.

## Edge cases

- Multiple zeros in the same row/col → sets handle the duplicates.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
