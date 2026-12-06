"""
58. Length of Last Word
https://leetcode.com/problems/length-of-last-word/
"""


class Solution(object):
    def lengthOfLastWord(self, s):
        """
        :type s: str
        :rtype: int
        """
        s = s.strip().split(" ")
        return len(s[-1])



if __name__ == "__main__":
    sol = Solution()

    print(sol.lengthOfLastWord("Hello World"))                  # 5
    print(sol.lengthOfLastWord("   fly me   to   the moon  "))  # 4
    print(sol.lengthOfLastWord("luffy is still joyboy"))        # 6
