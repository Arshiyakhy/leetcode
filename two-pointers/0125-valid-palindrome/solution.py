"""
125. Valid Palindrome
https://leetcode.com/problems/valid-palindrome/
"""


class Solution(object):
    def isPalindrome(self, s):
        """
        :type s: str
        :rtype: bool
        """
        d = []
        s = s.lower()
        for char in s:
            if char.isalnum():
                d.append(char)
        return d == d[::-1]



if __name__ == "__main__":
    sol = Solution()

    print(sol.isPalindrome("A man, a plan, a canal: Panama"))  # True
    print(sol.isPalindrome("race a car"))                      # False
    print(sol.isPalindrome(" "))                               # True
