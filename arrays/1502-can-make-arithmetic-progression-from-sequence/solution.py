"""
1502. Can Make Arithmetic Progression From Sequence
https://leetcode.com/problems/can-make-arithmetic-progression-from-sequence/
"""


class Solution(object):
    def canMakeArithmeticProgression(self, arr):
        """
        :type arr: List[int]
        :rtype: bool
        """
        arr.sort()
        m = abs(arr[0] - arr[1])
        for i in range(len(arr) - 1):
            if abs(arr[i] - arr[i + 1]) != m:
                return False
        return True



if __name__ == "__main__":
    sol = Solution()

    print(sol.canMakeArithmeticProgression([3, 5, 1]))  # True
    print(sol.canMakeArithmeticProgression([1, 2, 4]))  # False
