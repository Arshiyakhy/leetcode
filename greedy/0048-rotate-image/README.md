<!--
Title: Rotate Image
Difficulty: Medium
Topic: Array, Math, Matrix
Link: https://leetcode.com/problems/rotate-image/
Time: O(n²)
Space: O(n²)
Pattern: Copy, then place rotated
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="48. Rotate Image · Medium · O(n²) time, O(n²) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/rotate-image/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Rotate an `n × n` matrix 90° clockwise, in place.

| Input | Output |
| :-- | :-- |
| `[[1,2,3],[4,5,6],[7,8,9]]` | `[[7,4,1],[8,5,2],[9,6,3]]` |

## The idea

> [!TIP]
> Clockwise rotation sends row r, column c to row c, column n − 1 − r. In-place trick: transpose, then reverse each row.

Your version copies the matrix and writes each value into its rotated position, which is easy to get right but uses O(n²) extra space. The in-place approach uses two operations that each swap values without extra storage: a transpose swaps across the diagonal, then reversing each row flips left to right. Together they make a 90° clockwise turn.

## The code

```c
void rotate(int** matrix, int matrixSize, int* matrixColSize) {
    int matrix2[matrixSize][matrixSize];
    for(int i=0;i<matrixSize;i++){
        for(int j=0;j<matrixSize;j++){
            matrix2[i][j]=matrix[i][j];
        }
    }
    for(int k=0;k<matrixSize;k++){
        for(int n=matrixSize-1;n>=0;n--){
            int c=matrixSize-1-n;
            matrix[k][c]=matrix2[n][k];
        }
    }
}
```

- `matrix[k][n - 1 - row] = matrix2[row][k]`: column `k` of the original becomes row `k`, read bottom to top.
- In-place version (O(1) extra):

```c
for (int i = 0; i < n; i++)
    for (int j = i + 1; j < n; j++) { int t = m[i][j]; m[i][j] = m[j][i]; m[j][i] = t; }
for (int i = 0; i < n; i++)
    for (int l = 0, r = n - 1; l < r; l++, r--) { int t = m[i][l]; m[i][l] = m[i][r]; m[i][r] = t; }
```

## Complexity

- **Time:** O(n²)
- **Space:** O(n²)

## Pattern to remember

> [!IMPORTANT]
> **Rotation = transpose + reverse.** Counter-clockwise is transpose + reverse each column.

## Edge cases

- `1 × 1` → unchanged.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
