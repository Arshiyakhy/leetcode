"""
56. Merge Intervals
https://leetcode.com/problems/merge-intervals/
"""

from typing import List


class Solution:
    def merge(self, intervals: List[List[int]]) -> List[List[int]]:
        intervals.sort()
        result = [intervals[0]]
        for start, end in intervals[1:]:
            last = result[-1]
            if start <= last[1]:
                last[1] = max(last[1], end)
            else:
                result.append([start, end])
        return result



if __name__ == "__main__":
    sol = Solution()

    print(sol.merge([[1, 3], [2, 6], [8, 10], [15, 18]]))  # [[1, 6], [8, 10], [15, 18]]
    print(sol.merge([[1, 4], [4, 5]]))                     # [[1, 5]]
    print(sol.merge([[1, 4], [2, 3]]))                     # [[1, 4]]
