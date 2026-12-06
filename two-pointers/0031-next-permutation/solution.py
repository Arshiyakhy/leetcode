"""
31. Next Permutation
https://leetcode.com/problems/next-permutation/
"""


class Solution(object):
    def nextPermutation(self, nums):
        """
        :type nums: List[int]
        :rtype: None Do not return anything, modify nums in-place instead.
        """
        i = len(nums) - 2
        while i >= 0 and nums[i] >= nums[i + 1]:
            i -= 1
        if i >= 0:
            j = len(nums) - 1
            while nums[j] <= nums[i]:
                j -= 1
            nums[i], nums[j] = nums[j], nums[i]
        nums[i + 1:] = reversed(nums[i + 1:])



if __name__ == "__main__":
    sol = Solution()

    for nums in ([1, 2, 3], [3, 2, 1], [1, 1, 5], [1, 3, 2]):
        sol.nextPermutation(nums)
        print(nums)
    # [1, 3, 2]
    # [1, 2, 3]
    # [1, 5, 1]
    # [2, 1, 3]
