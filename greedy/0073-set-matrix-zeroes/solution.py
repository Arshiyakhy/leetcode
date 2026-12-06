"""
73. Set Matrix Zeroes
https://leetcode.com/problems/set-matrix-zeroes/
"""

from typing import List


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



if __name__ == "__main__":
    sol = Solution()

    m = [[1, 1, 1], [1, 0, 1], [1, 1, 1]]
    sol.setZeroes(m)
    print(m)  # [[1, 0, 1], [0, 0, 0], [1, 0, 1]]
    m = [[0, 1, 2, 0], [3, 4, 5, 2], [1, 3, 1, 5]]
    sol.setZeroes(m)
    print(m)  # [[0, 0, 0, 0], [0, 4, 5, 0], [0, 3, 1, 0]]
