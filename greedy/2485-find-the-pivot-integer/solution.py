"""
2485. Find the Pivot Integer
https://leetcode.com/problems/find-the-pivot-integer/
"""


class Solution(object):
    def pivotInteger(self, n):
        """
        :type n: int
        :rtype: int
        """
        total = n * (n + 1) // 2
        left_sum = 0
        for x in range(1, n + 1):
            left_sum += x
            right_sum = total - left_sum + x
            if left_sum == right_sum:
                return x
        return -1



if __name__ == "__main__":
    sol = Solution()

    print(sol.pivotInteger(8))  # 6
    print(sol.pivotInteger(1))  # 1
    print(sol.pivotInteger(4))  # -1
