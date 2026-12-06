"""
11. Container With Most Water
https://leetcode.com/problems/container-with-most-water/
"""

from typing import List


class Solution:
    def maxArea(self, height: List[int]) -> int:
        left = 0
        right = len(height) - 1
        max_area = 0
        max_height = 0
        while left < right:
            max_height = min(height[left], height[right])
            if max_height * (right - left) > max_area:
                max_area = max_height * (right - left)
            if height[left] < height[right]:
                left += 1
            else:
                right -= 1
        return max_area



if __name__ == "__main__":
    sol = Solution()

    print(sol.maxArea([1, 8, 6, 2, 5, 4, 8, 3, 7]))  # 49
    print(sol.maxArea([1, 1]))                       # 1
