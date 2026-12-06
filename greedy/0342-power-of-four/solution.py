"""
342. Power of Four
https://leetcode.com/problems/power-of-four/
"""


class Solution(object):
    def isPowerOfFour(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n <= 0:
            return False
        while n % 4 == 0:
            n = n // 4
        return n == 1



if __name__ == "__main__":
    sol = Solution()

    print(sol.isPowerOfFour(64))  # True
    print(sol.isPowerOfFour(1))   # True
    print(sol.isPowerOfFour(0))   # False
    print(sol.isPowerOfFour(17))  # False
