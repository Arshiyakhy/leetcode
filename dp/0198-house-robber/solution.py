"""
198. House Robber
https://leetcode.com/problems/house-robber/
"""

from typing import List


class Solution:
    def rob(self, nums: List[int]) -> int:
        n = len(nums)
        memo = {}

        def f(i):
            if i < 0:
                return 0
            if i in memo:
                return memo[i]
            memo[i] = max(f(i - 2), f(i - 3)) + nums[i]
            return memo[i]

        return max(f(n - 1), f(n - 2))



if __name__ == "__main__":
    sol = Solution()

    print(sol.rob([1, 2, 3, 1]))     # 4
    print(sol.rob([2, 7, 9, 3, 1]))  # 12
    print(sol.rob([5]))              # 5
