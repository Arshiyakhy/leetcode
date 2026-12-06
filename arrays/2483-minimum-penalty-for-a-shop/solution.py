"""
2483. Minimum Penalty for a Shop
https://leetcode.com/problems/minimum-penalty-for-a-shop/
"""


class Solution:
    def bestClosingTime(self, customers: str) -> int:
        penalty = customers.count("Y")
        best = penalty
        best_hour = 0
        for i, c in enumerate(customers):
            if c == "Y":
                penalty -= 1
            else:
                penalty += 1
            if penalty < best:
                penalty = best
                best_hour = i + 1
        return best_hour



if __name__ == "__main__":
    sol = Solution()

    print(sol.bestClosingTime("YYNY"))   # 2
    print(sol.bestClosingTime("NNNNN"))  # 0
    print(sol.bestClosingTime("YYYY"))   # 4
    print(sol.bestClosingTime("YNYY"))   # 4
