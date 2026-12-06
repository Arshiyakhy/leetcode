<!--
Title: Valid Sudoku
Difficulty: Medium
Topic: Hash Set, Matrix
Link: https://leetcode.com/problems/valid-sudoku/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="36. Valid Sudoku · Medium · O(1) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/valid-sudoku/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Determine whether a partially filled 9×9 Sudoku board is valid: no digit repeats within any row, column, or 3×3 box. (It doesn't need to be solvable.)

## The idea

> [!TIP]
> Keep a set for every row, every column and every 3×3 box. A digit already in any of its three sets breaks the rules.

Each cell belongs to exactly one row, one column, and one box. The box index is just `(r // 3, c // 3)` — integer division collapses the 9×9 grid into a 3×3 grid of boxes. Keep a set of seen digits for every row, column, and box, and check all three in one pass.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 36. Valid Sudoku" src="assets/walkthrough-light.svg" width="100%">
</picture>

The board is scanned row by row. The blue band is the current row and column, the outlined block is the current 3×3 box.

## The code

```python
class Solution(object):
    def isValidSudoku(self, board):
        """
        :type board: List[List[str]]
        :rtype: bool
        """
        cols = defaultdict(set)
        rows = defaultdict(set)
        squares = defaultdict(set)
        for r in range(9):
            for c in range(9):
                if board[r][c] == '.':
                    continue
                if board[r][c] in rows[r] or board[r][c] in cols[c] or board[r][c] in squares[r // 3, c // 3]:
                    return False
                cols[c].add(board[r][c])
                rows[r].add(board[r][c])
                squares[r // 3, c // 3].add(board[r][c])

        return True
```

- Three `defaultdict(set)`s: `rows[r]`, `cols[c]`, `squares[(r//3, c//3)]`.
- Skip empty cells (`'.'`).
- If the digit is already in any of its three sets → invalid.
- Otherwise record it in all three.

## Complexity

- **Time:** O(81) = O(1) — the board size is fixed.
- **Space:** O(81) = O(1).

## Pattern to remember

> [!IMPORTANT]
> **Hash set for duplicate detection + index math to identify groups.** The `(r // 3, c // 3)` trick is the reusable part.

## Edge cases

- Empty board → valid.
- Duplicate in a box but not in its row/column → caught by `squares`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
