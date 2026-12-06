"""
28. Find the Index of the First Occurrence in a String
https://leetcode.com/problems/find-the-index-of-the-first-occurrence-in-a-string/
"""


class Solution(object):
    def strStr(self, haystack, needle):
        """
        :type haystack: str
        :type needle: str
        :rtype: int
        """
        # Edge case: empty needle should return 0
        if needle == "":
            return 0

        # Scan haystack up to where needle can still fit
        for i in range(len(haystack) - len(needle) + 1):
            # Compare substring of haystack with needle
            if haystack[i:i + len(needle)] == needle:
                return i
        return -1



if __name__ == "__main__":
    sol = Solution()

    print(sol.strStr("sadbutsad", "sad"))   # 0
    print(sol.strStr("leetcode", "leeto"))  # -1
    print(sol.strStr("hello", "ll"))        # 2
