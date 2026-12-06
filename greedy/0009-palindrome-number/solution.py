"""
9. Palindrome Number
https://leetcode.com/problems/palindrome-number/
"""


class Solution(object):
    def isPalindrome(self, x):
        """
        :type x: int
        :rtype: bool
        """
        s = str(x)
        return s == s[::-1]



if __name__ == "__main__":
    sol = Solution()

    print(sol.isPalindrome(121))   # True
    print(sol.isPalindrome(-121))  # False
    print(sol.isPalindrome(10))    # False
