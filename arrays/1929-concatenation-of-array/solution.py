"""
1929. Concatenation of Array
https://leetcode.com/problems/concatenation-of-array/
"""


class Solution(object):
    def getConcatenation(self, nums):
        """
        :type nums: List[int]
        :rtype: List[int]
        """
        array = []
        for i in range(2):
            for n in nums:
                array.append(n)
        return array



if __name__ == "__main__":
    sol = Solution()

    print(sol.getConcatenation([1, 2, 1]))     # [1, 2, 1, 1, 2, 1]
    print(sol.getConcatenation([1, 3, 2, 1]))  # [1, 3, 2, 1, 1, 3, 2, 1]
