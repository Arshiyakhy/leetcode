"""
70. Climbing Stairs
https://leetcode.com/problems/climbing-stairs/
"""


class Solution:
    def climbStairs(self, n: int) -> int:
        dp = [0] * (n + 1)
        dp[0] = 1
        dp[1] = 1
        for i in range(2, n + 1):
            dp[i] = dp[i - 1] + dp[i - 2]
        return dp[n]



if __name__ == "__main__":
    sol = Solution()

    print(sol.climbStairs(2))  # 2
    print(sol.climbStairs(3))  # 3
    print(sol.climbStairs(5))  # 8
