"""
69. Sqrt(x)
https://leetcode.com/problems/sqrtx/
"""

from math import floor, sqrt


class Solution(object):
    def mySqrt(self, x):
        """
        :type x: int
        :rtype: int
        """
        return int(floor(sqrt(abs(x))))



if __name__ == "__main__":
    sol = Solution()

    print(sol.mySqrt(4))  # 2
    print(sol.mySqrt(8))  # 2
    print(sol.mySqrt(0))  # 0
