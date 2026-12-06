"""
347. Top K Frequent Elements
https://leetcode.com/problems/top-k-frequent-elements/
"""


class Solution(object):
    def topKFrequent(self, nums, k):
        """
        :type nums: List[int]
        :type k: int
        :rtype: List[int]
        """
        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)
        for n, c in count.items():
            freq[c].append(n)

        res = []
        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res



if __name__ == "__main__":
    sol = Solution()

    print(sol.topKFrequent([1, 1, 1, 2, 2, 3], 2))  # [1, 2]
    print(sol.topKFrequent([1], 1))                 # [1]
