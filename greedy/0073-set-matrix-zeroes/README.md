# 73. Set Matrix Zeroes

**Link:** https://leetcode.com/problems/set-matrix-zeroes/
**Difficulty:** Medium
**Topic:** Matrix, Hash Set

## Problem

If an element is `0`, set its entire row and column to `0`, in place.

## The Key Insight

Zeroing as you scan would create new zeros that wrongly spread. So split it into two passes: first **record** which rows and columns contain a zero, then **apply**.

## Approach (your solution)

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

## Pattern to Remember

**Record then apply** to avoid in-place updates contaminating your own scan.

## Edge Cases Handled

- Multiple zeros in the same row/col → sets handle the duplicates.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
