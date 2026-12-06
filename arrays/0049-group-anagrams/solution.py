"""
49. Group Anagrams
https://leetcode.com/problems/group-anagrams/
"""

from collections import defaultdict


class Solution(object):
    def groupAnagrams(self, strs):
        """
        :type strs: List[str]
        :rtype: List[List[str]]
        """
        res = defaultdict(list)
        for s in strs:
            count = [0] * 26
            for c in s:
                count[ord(c) - ord("a")] += 1
            res[tuple(count)].append(s)
        return res.values()



if __name__ == "__main__":
    sol = Solution()

    print(list(sol.groupAnagrams(["eat", "tea", "tan", "ate", "nat", "bat"])))
    # [['eat', 'tea', 'ate'], ['tan', 'nat'], ['bat']]
    print(list(sol.groupAnagrams([""])))   # [['']]
    print(list(sol.groupAnagrams(["a"])))  # [['a']]
