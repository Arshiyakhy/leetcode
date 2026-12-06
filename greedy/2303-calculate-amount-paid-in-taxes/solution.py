"""
2303. Calculate Amount Paid in Taxes
https://leetcode.com/problems/calculate-amount-paid-in-taxes/
"""

from typing import List


class Solution:
    def calculateTax(self, brackets: List[List[int]], income: int) -> float:
        tax = 0
        prev = 0
        for upper, percent in brackets:
            taxable = min(income, upper - prev)
            tax += taxable * percent / 100
            income -= taxable
            prev = upper
            if income == 0:
                break
        return tax



if __name__ == "__main__":
    sol = Solution()

    print(sol.calculateTax([[3, 50], [7, 10], [12, 25]], 10))  # 2.65
    print(sol.calculateTax([[1, 0], [4, 25], [5, 50]], 2))     # 0.25
    print(sol.calculateTax([[2, 50]], 0))                      # 0.0
