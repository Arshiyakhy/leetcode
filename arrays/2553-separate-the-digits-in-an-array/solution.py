"""
2553. Separate the Digits in an Array
https://leetcode.com/problems/separate-the-digits-in-an-array/
"""


class Solution(object):
    def separateDigits(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        return [int(d) for n in nums for d in str(n)]



if __name__ == "__main__":
    sol = Solution()

    print(sol.separateDigits([13, 25, 83, 77]))  # [1, 3, 2, 5, 8, 3, 7, 7]
    print(sol.separateDigits([7, 1, 3, 9]))      # [7, 1, 3, 9]
