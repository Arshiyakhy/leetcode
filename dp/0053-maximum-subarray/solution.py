"""
53. Maximum Subarray
https://leetcode.com/problems/maximum-subarray/
"""


class Solution:
    def maxSubArray(self, nums):
        maxSub, curSum = nums[0], 0
        for num in nums:
            if curSum < 0:
                curSum = 0
            curSum += num
            maxSub = max(maxSub, curSum)
        return maxSub


if __name__ == "__main__":
    sol = Solution()

    print(sol.maxSubArray([-2, 1, -3, 4, -1, 2, 1, -5, 4]))  # 6
    print(sol.maxSubArray([1]))                              # 1
    print(sol.maxSubArray([-3, -1, -2]))                     # -1
