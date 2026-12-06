<!--
Title: Fizz Buzz
Difficulty: Easy
Topic: Math, String, Simulation
Link: https://leetcode.com/problems/fizz-buzz/
Time: O(n)
Space: O(1) extra
Pattern: Check the most specific case first
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="412. Fizz Buzz · Easy · O(n) time, O(1) extra space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/fizz-buzz/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

For `i` from 1 to `n`, output `"FizzBuzz"` if divisible by 3 and 5, `"Fizz"` if by 3, `"Buzz"` if by 5, otherwise the number as a string.

| Input | Output |
| :-- | :-- |
| `n = 5` | `["1","2","Fizz","4","Buzz"]` |

## The idea

> [!TIP]
> Test 'divisible by both' before the single cases; otherwise 15 would stop at 'Fizz'.

An `if / elif` chain stops at the first true condition, so the most specific case has to come first.

## The code

```python
class Solution(object):
    def fizzBuzz(self, n):
        """
        :type n: int
        :rtype: List[str]
        """
        output = []

        # Loop from 1 up to n (inclusive)
        for i in range(1, n + 1):

            # Rule 1: Check if divisible by both 3 and 5 (or divisible by 15)
            if i % 3 == 0 and i % 5 == 0:
                output.append("FizzBuzz")

            # Rule 2: Check if divisible by 3
            elif i % 3 == 0:
                output.append("Fizz")

            # Rule 3: Check if divisible by 5
            elif i % 5 == 0:
                output.append("Buzz")

            # Rule 4: Just keep the number (as a string)
            else:
                output.append(str(i))

        return output
```

- `i % 3 == 0 and i % 5 == 0` (or `i % 15 == 0`) goes first.
- Building the string (`"Fizz" * (i % 3 == 0) + "Buzz" * (i % 5 == 0) or str(i)`) scales to more rules without new branches.

## Complexity

- **Time:** O(n)
- **Space:** O(1) extra

## Pattern to remember

> [!IMPORTANT]
> **Order conditions from most to least specific** in an `if / elif` chain.

## Edge cases

- `n = 1` → `["1"]`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
