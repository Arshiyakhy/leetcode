"""
518. Coin Change II
https://leetcode.com/problems/coin-change-ii/
"""


class Solution:
    def change(self, amount: int, coins: list[int]) -> int:
        row = len(coins) + 1
        col = amount + 1
        dp = [[0] * col for _ in range(row)]
        for c in range(1, col):
            dp[0][c] = 0
        for r in range(row):
            dp[r][0] = 1
        for x in range(1, row):
            for y in range(1, col):
                if (y - coins[x - 1]) >= 0:
                    dp[x][y] = dp[x - 1][y] + dp[x][y - coins[x - 1]]
                else:
                    dp[x][y] = dp[x - 1][y]
        return dp[-1][-1]


if __name__ == "__main__":
    sol = Solution()

    print(sol.change(5, [1, 2, 5]))   # 4
    print(sol.change(3, [2]))         # 0
    print(sol.change(10, [10]))       # 1
    print(sol.change(0, [7]))         # 1
