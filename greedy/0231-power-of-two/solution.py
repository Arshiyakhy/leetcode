"""
231. Power of Two
https://leetcode.com/problems/power-of-two/
"""


class Solution(object):
    def isPowerOfTwo(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n <= 0:
            return False
        while n % 2 == 0:
            n = n // 2
        return n == 1



if __name__ == "__main__":
    sol = Solution()

    print(sol.isPowerOfTwo(8))  # True
    print(sol.isPowerOfTwo(1))   # True
    print(sol.isPowerOfTwo(0))   # False
    print(sol.isPowerOfTwo(5))  # False
