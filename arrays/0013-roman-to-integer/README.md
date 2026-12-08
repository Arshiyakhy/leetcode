<!--
Title: Roman to Integer
Difficulty: Easy
Topic: Hash Table, Math, String
Link: https://leetcode.com/problems/roman-to-integer/
Time: O(n)
Space: O(1)
Pattern: Subtract when a smaller symbol comes first
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="13. Roman to Integer · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/roman-to-integer/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Convert a Roman numeral (I, V, X, L, C, D, M) to an integer.

| Input | Output |
| :-- | :-- |
| `s = "III"` | `3` |
| `s = "LVIII"` | `58` |
| `s = "MCMXCIV"` | `1994` |

## The idea

> [!TIP]
> Add each symbol's value, except when it's smaller than the next symbol: then subtract it (IV = −1 + 5).

Subtractive pairs (IV, IX, XL, XC, CD, CM) are the only time a smaller symbol comes before a larger one. Subtracting the smaller one and then adding the larger one gives the pair's value without special-casing each pair.

## The code

```python
class Solution(object):
    VALUES = {"I": 1, "V": 5, "X": 10, "L": 50, "C": 100, "D": 500, "M": 1000}

    def romanToInt(self, s):
        values = Solution.VALUES
        total = 0
        for i in range(len(s)):
            if i + 1 < len(s) and values[s[i]] < values[s[i + 1]]:
                total -= values[s[i]]
            else:
                total += values[s[i]]
        return total
```

- `VALUES` is a class-level dict so it's built once.
- `i + 1 < len(s)` guards the lookahead on the last character.

## Another way I solved it

My first accepted version spelled out every case by hand: for `I`, `X` and `C`, peek at the next letter to catch the six subtractive pairs (IV, IX, XL, XC, CD, CM), otherwise add the letter's value.

<details>
<summary><b>Show the code</b></summary>

```python
class Solution(object):
    def romanToInt(self, s):
        output = 0
        i = 0
        lst = list(s)

        while i < len(lst):
            if lst[i] == "I":
                if i + 1 < len(lst) and lst[i+1] == "V":
                    output += 4
                    i += 2
                elif i + 1 < len(lst) and lst[i+1] == "X":
                    output += 9
                    i += 2
                else:
                    output += 1
                    i += 1

            elif lst[i] == "X":
                if i + 1 < len(lst) and lst[i+1] == "L":
                    output += 40
                    i += 2
                elif i + 1 < len(lst) and lst[i+1] == "C":
                    output += 90
                    i += 2
                else:
                    output += 10
                    i += 1

            elif lst[i] == "C":
                if i + 1 < len(lst) and lst[i+1] == "D":
                    output += 400
                    i += 2
                elif i + 1 < len(lst) and lst[i+1] == "M":
                    output += 900
                    i += 2
                else:
                    output += 100
                    i += 1

            elif lst[i] == "V":
                output += 5
                i += 1
            elif lst[i] == "L":
                output += 50
                i += 1
            elif lst[i] == "D":
                output += 500
                i += 1
            elif lst[i] == "M":
                output += 1000
                i += 1

        return output
```

</details>

- Also O(n), but 50 lines of branches where the version above needs one rule: **a smaller value before a larger one is subtracted.**
- Seeing the pattern behind the six special cases is what shrinks it.

Accepted on LeetCode in 15 ms.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Lookahead by one** to decide how to treat the current element.

## Edge cases

- Single symbol.
- `MCMXCIV` uses three subtractive pairs.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
