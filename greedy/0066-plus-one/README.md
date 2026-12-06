# 66. Plus One

**Link:** https://leetcode.com/problems/plus-one/
**Difficulty:** Easy
**Topic:** Array, Math

## Problem

A large integer is given as an array of digits. Add one and return the resulting digits.

## The Key Insight

Add from the right, like by hand. A digit below 9 absorbs the `+1` and we're done; a `9` becomes `0` and carries left. If every digit was `9`, we need a new leading `1`.

## Approach (your solution)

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

## Pattern to Remember

**Manual carry propagation** (also Add Binary, Add Two Numbers).

## Edge Cases Handled

- All nines → length grows by one.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
