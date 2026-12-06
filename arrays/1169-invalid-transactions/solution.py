"""
1169. Invalid Transactions
https://leetcode.com/problems/invalid-transactions/
"""

from typing import List


class Solution:
    def invalidTransactions(self, transactions: List[str]) -> List[str]:
        parsed = []
        for t in transactions:
            name, time, amount, city = t.split(",")
            parsed.append((name, int(time), int(amount), city))
        result = []
        for i in range(len(parsed)):
            name1, time1, amount1, city1 = parsed[i]
            if amount1 > 1000:
                result.append(transactions[i])
                continue
            for j in range(len(parsed)):
                name2, time2, amount2, city2 = parsed[j]
                if name1 == name2 and city1 != city2 and abs(time1 - time2) <= 60:
                    result.append(transactions[i])
                    break
        return result



if __name__ == "__main__":
    sol = Solution()

    print(sol.invalidTransactions(["alice,20,800,mtv", "alice,50,100,beijing"]))  # both
    print(sol.invalidTransactions(["alice,20,800,mtv", "alice,50,1200,mtv"]))     # ['alice,50,1200,mtv']
    print(sol.invalidTransactions(["alice,20,800,mtv", "bob,50,1200,mtv"]))       # ['bob,50,1200,mtv']
