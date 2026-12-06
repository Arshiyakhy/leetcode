"""
139. Word Break
https://leetcode.com/problems/word-break/
"""

from typing import List


class Solution:
    def wordBreak(self, s: str, wordDict: List[str]) -> bool:
        memo = {}

        def f(i):
            if i == 0:
                return True
            if i in memo:
                return memo[i]
            for word in wordDict:
                if i - len(word) < 0:
                    continue
                if s[:i].endswith(word):
                    if f(i - len(word)):
                        memo[i] = True
                        return memo[i]
            memo[i] = False
            return memo[i]

        return f(len(s))



if __name__ == "__main__":
    sol = Solution()

    print(sol.wordBreak("leetcode", ["leet", "code"]))                       # True
    print(sol.wordBreak("applepenapple", ["apple", "pen"]))                  # True
    print(sol.wordBreak("catsandog", ["cats", "dog", "sand", "and", "cat"]))  # False
