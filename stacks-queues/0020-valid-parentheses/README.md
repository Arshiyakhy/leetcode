# 20. Valid Parentheses

**Link:** https://leetcode.com/problems/valid-parentheses/
**Difficulty:** Easy
**Topic:** Stack, String

## Problem

Given a string of `()[]{}`, determine if every bracket is closed by the same type in the correct order.

## The Key Insight

The most recently opened bracket must be the first one closed — that's **LIFO**, i.e. a stack. A map from closing → opening bracket makes the matching check one line.

## Approach (your solution)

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

## Pattern to Remember

**Stack for nested/matching structure** (brackets, HTML tags, undo history).

## Edge Cases Handled

- Closing bracket with empty stack (`")"`) → the `stack and` guard returns `False`.
- Leftover openers (`"(("`) → stack not empty → `False`.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
