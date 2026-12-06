"""
27. Remove Element
https://leetcode.com/problems/remove-element/
"""


class Solution(object):
    def removeElement(self, nums, val):
        """
        :type nums: List[int]
        :type val: int
        :rtype: int
        """
        k = 0
        for i in range(len(nums)):
            if nums[i] != val:
                nums[k] = nums[i]
                k += 1
        return k



if __name__ == "__main__":
    sol = Solution()

    nums = [3, 2, 2, 3]
    k = sol.removeElement(nums, 3)
    print(k, nums[:k])  # 2 [2, 2]
    nums = [0, 1, 2, 2, 3, 0, 4, 2]
    k = sol.removeElement(nums, 2)
    print(k, nums[:k])  # 5 [0, 1, 3, 0, 4]
