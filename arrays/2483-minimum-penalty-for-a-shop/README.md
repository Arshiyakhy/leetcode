<!--
Title: Minimum Penalty for a Shop
Difficulty: Medium
Topic: String, Prefix Sum
Link: https://leetcode.com/problems/minimum-penalty-for-a-shop/
Time: O(n)
Space: O(1)
Pattern: Running penalty as the closing hour moves
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="2483. Minimum Penalty for a Shop · Medium · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/minimum-penalty-for-a-shop/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

`customers[i]` is `'Y'` if customers come at hour `i`, `'N'` if not. Closing at hour `j` costs 1 for every open hour with no customers and 1 for every closed hour with customers. Return the earliest hour with the minimum penalty.

| Input | Output |
| :-- | :-- |
| `customers = "YYNY"` | `2` |
| `customers = "NNNNN"` | `0` |
| `customers = "YYYY"` | `4` |

## The idea

> [!TIP]
> Closing at hour 0 costs one per 'Y'. Moving the closing time past hour i saves 1 if it was a 'Y' and costs 1 if it was an 'N'.

Start with the penalty for closing immediately: every `'Y'` is a missed customer. Then slide the closing hour right one step at a time and update the penalty by ±1. Only strictly better penalties move `best_hour`, which keeps the earliest hour on ties.

## The code

```python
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
```

- `penalty` starts as `customers.count("Y")`, the cost of closing at hour 0.
- Each step: `'Y'` → `penalty -= 1`, `'N'` → `penalty += 1`.
- Your version resets `penalty = best` when it finds a new minimum. That looks odd, but it works: from then on `penalty − best` still equals the true penalty minus the true minimum, so `penalty < best` fires at exactly the same hours. The textbook form is `best = penalty`.

## Another way I solved it

The textbook version, with `best = penalty` when a new minimum is found.

```python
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
                best = penalty
                best_hour = i +1
        return best_hour
```

- Same O(n) one-pass scan as above; the only difference is that `best` is updated instead of `penalty` being reset.

Accepted on LeetCode in 51 ms.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Prefix sums as a running delta.** When moving a split point changes the cost by a known amount per step, update it in O(1) instead of recomputing.

## Edge cases

- All `'N'` → close at hour 0.
- All `'Y'` → stay open the whole day (`n`).
- Ties keep the earliest hour because only `<` updates the answer.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
