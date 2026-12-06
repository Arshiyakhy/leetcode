"""
263. Ugly Number
https://leetcode.com/problems/ugly-number/
"""


class Solution(object):
    def isUgly(self, n):
        """
        :type n: int
        :rtype: bool
        """
        if n <= 0:
            return False
        for p in [2, 3, 5]:
            while n % p == 0:
                n = n // p
        return n == 1



if __name__ == "__main__":
    sol = Solution()

    print(sol.isUgly(6))   # True
    print(sol.isUgly(1))   # True
    print(sol.isUgly(14))  # False
