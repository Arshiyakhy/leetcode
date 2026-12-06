"""
242. Valid Anagram
https://leetcode.com/problems/valid-anagram/
"""


class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        alphabet = {}
        if len(s) != len(t):
            return False
        for ch in s:
            alphabet[ch] = alphabet.get(ch, 0) + 1
        for ch in t:
            alphabet[ch] = alphabet.get(ch, 0) - 1
        for counts in alphabet.values():
            if counts != 0:
                return False
        return True



if __name__ == "__main__":
    sol = Solution()

    print(sol.isAnagram("anagram", "nagaram"))  # True
    print(sol.isAnagram("rat", "car"))          # False
    print(sol.isAnagram("a", "ab"))             # False
