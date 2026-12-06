"""
64. Minimum Path Sum
https://leetcode.com/problems/minimum-path-sum/
"""

from typing import List


class Solution:
    def minPathSum(self, grid: List[List[int]]) -> int:
        rows = len(grid)
        cols = len(grid[0])
        dp = [[0] * cols for _ in range(rows)]
        dp[0][0] = grid[0][0]
        for j in range(1, cols):
            dp[0][j] = dp[0][j - 1] + grid[0][j]
        for i in range(1, rows):
            dp[i][0] = dp[i - 1][0] + grid[i][0]
        for x in range(1, rows):
            for y in range(1, cols):
                dp[x][y] = min(dp[x - 1][y], dp[x][y - 1]) + grid[x][y]
        return dp[-1][-1]



if __name__ == "__main__":
    sol = Solution()

    print(sol.minPathSum([[1, 3, 1], [1, 5, 1], [4, 2, 1]]))  # 7
    print(sol.minPathSum([[1, 2, 3], [4, 5, 6]]))             # 12
