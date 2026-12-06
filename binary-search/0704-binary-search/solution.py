"""
704. Binary Search
https://leetcode.com/problems/binary-search/
"""


class Solution(object):
    def search(self, nums, target):
        """
        :type nums: List[int]
        :type target: int
        :rtype: int
        """
        low = 0
        high = len(nums) - 1
        while low <= high:
            mid = low + (high - low) // 2
            if nums[mid] == target:
                return mid
            elif nums[mid] < target:
                low = mid + 1
            else:
                high = mid - 1
        return -1



if __name__ == "__main__":
    sol = Solution()

    print(sol.search([-1, 0, 3, 5, 9, 12], 9))  # 4
    print(sol.search([-1, 0, 3, 5, 9, 12], 2))  # -1
    print(sol.search([5], 5))                   # 0
