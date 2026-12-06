"""
326. Power of Three
https://leetcode.com/problems/power-of-three/
"""


class Solution(object):
    def isPowerOfThree(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n <= 0:
            return False
        while n % 3 == 0:
            n = n // 3
        return n == 1



if __name__ == "__main__":
    sol = Solution()

    print(sol.isPowerOfThree(27))  # True
    print(sol.isPowerOfThree(1))   # True
    print(sol.isPowerOfThree(0))   # False
    print(sol.isPowerOfThree(10))  # False
