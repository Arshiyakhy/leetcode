<!--
Title: Plus One
Difficulty: Easy
Topic: Array, Math
Link: https://leetcode.com/problems/plus-one/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="66. Plus One · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/plus-one/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

A large integer is given as an array of digits. Add one and return the resulting digits.

## The idea

> [!TIP]
> Add from the last digit. A digit below 9 just goes up by 1 and you're done; a 9 becomes 0 and the carry moves left.

Add from the right, like by hand. A digit below 9 absorbs the `+1` and we're done; a `9` becomes `0` and carries left. If every digit was `9`, we need a new leading `1`.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 66. Plus One" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution(object):
    def plusOne(self, digits):
        """
        :type digits: List[int]
        :rtype: List[int]
        """
        for i in range(len(digits) - 1, -1, -1):
            if digits[i] < 9:
                digits[i] += 1
                return digits
            digits[i] = 0
        return [1] + digits
```

- Walk from the last digit.
- `< 9` → increment and return immediately.
- `== 9` → set to `0`, keep carrying.
- Loop finished → all nines → `[1] + digits`.

## Complexity

- **Time:** O(n) worst case (all 9s); usually O(1).
- **Space:** O(1) extra, except the new array in the all-9s case.

## Pattern to remember

> [!IMPORTANT]
> **Manual carry propagation** (also Add Binary, Add Two Numbers).

## Edge cases

- All nines → length grows by one.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
