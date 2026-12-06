"""
322. Coin Change
https://leetcode.com/problems/coin-change/
"""

from typing import List


class Solution:
    def coinChange(self, coins: List[int], amount: int) -> int:
        memo = {}

        def f(a):
            if a == 0:
                return 0
            if a < 0:
                return float('inf')
            if a in memo:
                return memo[a]
            best = float('inf')
            for coin in coins:
                best = min(best, f(a - coin) + 1)
            memo[a] = best
            return memo[a]

        result = f(amount)
        return -1 if result == float('inf') else result



if __name__ == "__main__":
    sol = Solution()

    print(sol.coinChange([1, 2, 5], 11))  # 3
    print(sol.coinChange([2], 3))         # -1
    print(sol.coinChange([1], 0))         # 0
