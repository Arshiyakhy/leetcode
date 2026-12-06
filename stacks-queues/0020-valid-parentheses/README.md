<!--
Title: Valid Parentheses
Difficulty: Easy
Topic: Stack, String
Link: https://leetcode.com/problems/valid-parentheses/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="20. Valid Parentheses · Easy · O(n) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/valid-parentheses/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given a string of `()[]{}`, determine if every bracket is closed by the same type in the correct order.

## The idea

> [!TIP]
> Push every opener. A closer must match the opener on top of the stack, which is the most recent one still open.

The most recently opened bracket must be the first one closed — that's **LIFO**, i.e. a stack. A map from closing → opening bracket makes the matching check one line.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 20. Valid Parentheses" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

```python
class Solution(object):
    def isValid(self, s):
        """
        :type s: str
        :rtype: bool
        """
        stack = []
        closeToOpen = {")": "(", "]": "[", "}": "{"}
        for c in s:
            if c in closeToOpen:
                if stack and stack[-1] == closeToOpen[c]:
                    stack.pop()
                else:
                    return False
            else:
                stack.append(c)
        return True if not stack else False
```

- Opening bracket → push.
- Closing bracket → the top of the stack must be its matching opener; pop it, otherwise invalid.
- At the end the stack must be empty (no unclosed openers).

## Complexity

- **Time:** O(n).
- **Space:** O(n) — worst case all openers.

## Pattern to remember

> [!IMPORTANT]
> **Stack for nested/matching structure** (brackets, HTML tags, undo history).

## Edge cases

- Closing bracket with empty stack (`")"`) → the `stack and` guard returns `False`.
- Leftover openers (`"(("`) → stack not empty → `False`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
