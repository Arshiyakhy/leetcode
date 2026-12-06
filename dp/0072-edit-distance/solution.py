"""
72. Edit Distance
https://leetcode.com/problems/edit-distance/
"""


class Solution:
    def minDistance(self, word1: str, word2: str) -> int:
        r = len(word1) + 1
        c = len(word2) + 1
        dp = [[0] * c for _ in range(r)]
        for y in range(1, c):
            dp[0][y] = dp[0][y - 1] + 1
        for x in range(1, r):
            dp[x][0] = dp[x - 1][0] + 1
        for i in range(1, r):
            for j in range(1, c):
                if word1[i - 1] == word2[j - 1]:
                    dp[i][j] = dp[i - 1][j - 1]
                else:
                    dp[i][j] = min(dp[i - 1][j], dp[i][j - 1], dp[i - 1][j - 1]) + 1
        return dp[-1][-1]


if __name__ == "__main__":
    sol = Solution()

    print(sol.minDistance("horse", "ros"))              # 3
    print(sol.minDistance("intention", "execution"))    # 5
    print(sol.minDistance("", "abc"))                   # 3
    print(sol.minDistance("same", "same"))              # 0
