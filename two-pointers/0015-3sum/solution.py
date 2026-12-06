"""
15. 3Sum
https://leetcode.com/problems/3sum/
"""

from typing import List


class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums.sort()
        result = []
        for i in range(len(nums)):
            if i > 0 and nums[i] == nums[i - 1]:
                continue
            right = len(nums) - 1
            left = i + 1
            while left < right:
                if nums[i] == -(nums[left] + nums[right]):
                    result.append([nums[i], nums[left], nums[right]])
                    right -= 1
                    left += 1
                    while left < right and nums[left] == nums[left - 1]:
                        left += 1
                    while left < right and nums[right] == nums[right + 1]:
                        right -= 1
                elif nums[i] > -(nums[left] + nums[right]):
                    right -= 1
                else:
                    left += 1
        return result



if __name__ == "__main__":
    sol = Solution()

    print(sol.threeSum([-1, 0, 1, 2, -1, -4]))  # [[-1, -1, 2], [-1, 0, 1]]
    print(sol.threeSum([0, 1, 1]))              # []
    print(sol.threeSum([0, 0, 0]))              # [[0, 0, 0]]
