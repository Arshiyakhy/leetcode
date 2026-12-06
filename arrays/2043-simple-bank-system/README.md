<!--
Title: Simple Bank System
Difficulty: Medium
Topic: Array, Hash Table, Design, Simulation
Link: https://leetcode.com/problems/simple-bank-system/
Time: O(1) per operation
Space: O(n)
Pattern: Validate, then mutate
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="2043. Simple Bank System · Medium · O(1) per operation time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/simple-bank-system/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Design a bank with `n` accounts (1-indexed) supporting `transfer`, `deposit` and `withdraw`. Each returns `false` if an account number is invalid or the balance is too low.

| Input | Output |
| :-- | :-- |
| `Bank([10, 100, 20, 50, 30])`, `withdraw(3, 10)` | `true` |
| `transfer(5, 1, 20)` | `true` |
| `deposit(6, 5)` | `false` (no account 6) |

## The idea

> [!TIP]
> Check every condition first and only touch balances once the whole operation is known to succeed.

Accounts are 1-indexed, so account `a` lives at `balance[a - 1]`. A small `valid()` helper keeps the range check in one place, and each operation returns `False` before changing anything.

## The code

```python
class Bank:

    def __init__(self, balance: List[int]):
        self.balance = balance

    def valid(self, account):
        return 1 <= account <= len(self.balance)

    def transfer(self, account1: int, account2: int, money: int) -> bool:
        if not self.valid(account1) or not self.valid(account2):
            return False
        if self.balance[account1 - 1] < money:
            return False
        self.balance[account2 - 1] += money
        self.balance[account1 - 1] -= money
        return True

    def deposit(self, account: int, money: int) -> bool:
        if not self.valid(account):
            return False
        self.balance[account - 1] += money
        return True

    def withdraw(self, account: int, money: int) -> bool:
        if not self.valid(account):
            return False
        if self.balance[account - 1] < money:
            return False
        self.balance[account - 1] -= money
        return True
```

- `valid(account)` is `1 <= account <= len(balance)`.
- `transfer` checks both accounts and the sender's balance before moving money.
- Nothing is modified on a failed call, so state never ends up half-updated.

## Complexity

- **Time:** O(1) per operation
- **Space:** O(n)

## Pattern to remember

> [!IMPORTANT]
> **Guard clauses before mutation.** Validate inputs up front, return early, then apply the change. The same habit prevents partial updates in real systems.

## Edge cases

- Account number `0` or above `n` → `False`.
- Withdrawing exactly the full balance is allowed (`<` not `<=`).
- Transfer to the same account works: subtract and add cancel out.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
