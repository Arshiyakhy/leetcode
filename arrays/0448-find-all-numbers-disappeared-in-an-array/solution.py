"""
448. Find All Numbers Disappeared in an Array
https://leetcode.com/problems/find-all-numbers-disappeared-in-an-array/
"""


class Solution(object):
    def findDisappearedNumbers(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        num_set = set(nums)
        output = []
        for i in range(1, len(nums) + 1):
            if i not in num_set:
                output.append(i)
        return output



if __name__ == "__main__":
    sol = Solution()

    print(sol.findDisappearedNumbers([4, 3, 2, 7, 8, 2, 3, 1]))  # [5, 6]
    print(sol.findDisappearedNumbers([1, 1]))                    # [2]
