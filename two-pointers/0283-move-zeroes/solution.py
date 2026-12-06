"""
283. Move Zeroes
https://leetcode.com/problems/move-zeroes/
"""


class Solution(object):
    def moveZeroes(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        slow = 0
        for fast in range(len(nums)):
            if nums[fast] != 0:
                nums[slow], nums[fast] = nums[fast], nums[slow]
                slow += 1



if __name__ == "__main__":
    sol = Solution()

    nums = [0, 1, 0, 3, 12]
    sol.moveZeroes(nums)
    print(nums)  # [1, 3, 12, 0, 0]
    nums = [0]
    sol.moveZeroes(nums)
    print(nums)  # [0]
