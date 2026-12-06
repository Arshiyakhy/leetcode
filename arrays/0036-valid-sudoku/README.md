# 36. Valid Sudoku

**Link:** https://leetcode.com/problems/valid-sudoku/
**Difficulty:** Medium
**Topic:** Hash Set, Matrix

## Problem

Determine whether a partially filled 9×9 Sudoku board is valid: no digit repeats within any row, column, or 3×3 box. (It doesn't need to be solvable.)

## The Key Insight

Each cell belongs to exactly one row, one column, and one box. The box index is just `(r // 3, c // 3)` — integer division collapses the 9×9 grid into a 3×3 grid of boxes. Keep a set of seen digits for every row, column, and box, and check all three in one pass.

## Approach (your solution)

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

## Pattern to Remember

**Hash set for duplicate detection + index math to identify groups.** The `(r // 3, c // 3)` trick is the reusable part.

## Edge Cases Handled

- Empty board → valid.
- Duplicate in a box but not in its row/column → caught by `squares`.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
