<!--
Title: Invalid Transactions
Difficulty: Medium
Topic: Array, Hash Table, String, Sorting
Link: https://leetcode.com/problems/invalid-transactions/
Time: O(n²)
Space: O(n)
Pattern: Parse once, compare every pair
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="1169. Invalid Transactions · Medium · O(n²) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/invalid-transactions/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Each transaction is `"name,time,amount,city"`. It's invalid if the amount is over 1000, or if the same name has another transaction in a different city within 60 minutes. Return all invalid ones.

| Input | Output |
| :-- | :-- |
| `["alice,20,800,mtv","alice,50,100,beijing"]` | both are invalid |

## The idea

> [!TIP]
> Parse every string once into a tuple, then for each transaction look for any other with the same name, a different city and a time gap of at most 60.

The second rule pairs transactions, so a direct way is to compare each one with all the others. Parsing up front avoids splitting strings again inside the double loop.

## The code

```python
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
```

- `parsed` holds `(name, time, amount, city)` with numbers converted to `int`.
- An amount over 1000 is invalid on its own, so `continue` skips the pair check.
- `break` after the first matching partner so a transaction is added once.
- Faster idea: group by name and sort by time, so only nearby transactions are compared.

## Complexity

- **Time:** O(n²)
- **Space:** O(n)

## Pattern to remember

> [!IMPORTANT]
> **Parse once, then brute-force pairs** when `n` is small (here up to 1000). Group by key first if you need it faster.

## Edge cases

- A transaction never matches itself because the city is the same.
- Duplicate identical strings are each reported.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
