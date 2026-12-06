"""
1143. Longest Common Subsequence
https://leetcode.com/problems/longest-common-subsequence/
"""


class Solution:
    def longestCommonSubsequence(self, text1: str, text2: str) -> int:
        r = len(text1) + 1
        c = len(text2) + 1
        dp = [[0] * c for _ in range(r)]
        for i in range(1, r):
            for j in range(1, c):
                if text1[i - 1] == text2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1] + 1
                else:
                    dp[i][j] = max(dp[i - 1][j], dp[i][j - 1])
        return dp[-1][-1]


if __name__ == "__main__":
    sol = Solution()

    print(sol.longestCommonSubsequence("abcde", "ace"))  # 3
    print(sol.longestCommonSubsequence("abc", "abc"))    # 3
    print(sol.longestCommonSubsequence("abc", "def"))    # 0
