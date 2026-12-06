"""
14. Longest Common Prefix
https://leetcode.com/problems/longest-common-prefix/
"""


class Solution(object):
    def longestCommonPrefix(self, strs):
        """
        :type strs: List[str]
        :rtype: str
        """
        if not strs:
            return ""
        strs.sort()
        first = strs[0]
        last = strs[-1]
        i = 0
        while i < len(first) and i < len(last) and first[i] == last[i]:
            i = i + 1
        return first[:i]



if __name__ == "__main__":
    sol = Solution()

    print(repr(sol.longestCommonPrefix(["flower", "flow", "flight"])))  # 'fl'
    print(repr(sol.longestCommonPrefix(["dog", "racecar", "car"])))     # ''
    print(repr(sol.longestCommonPrefix(["a"])))                        # 'a'
