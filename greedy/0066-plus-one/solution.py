"""
66. Plus One
https://leetcode.com/problems/plus-one/
"""


class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits



if __name__ == "__main__":
    sol = Solution()

    print(sol.plusOne([1, 2, 3]))  # [1, 2, 4]
    print(sol.plusOne([1, 2, 9]))  # [1, 3, 0]
    print(sol.plusOne([9, 9]))     # [1, 0, 0]
