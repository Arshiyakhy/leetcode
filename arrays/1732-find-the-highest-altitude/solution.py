"""
1732. Find the Highest Altitude
https://leetcode.com/problems/find-the-highest-altitude/
"""

from typing import List


class Solution:
    def largestAltitude(self, gain: List[int]) -> int:
        altitude = 0
        best = altitude
        for i in range(len(gain)):
            now = altitude + gain[i]
            best = max(best, now)
            altitude = now
        return best



if __name__ == "__main__":
    sol = Solution()

    print(sol.largestAltitude([-5, 1, 5, 0, -7]))           # 1
    print(sol.largestAltitude([-4, -3, -2, -1, 4, 3, 2]))   # 0
