# 155. Min Stack

**Link:** https://leetcode.com/problems/min-stack/
**Difficulty:** Medium
**Topic:** Stack, Design

## Problem

Design a stack supporting `push`, `pop`, `top`, and `getMin` — all in O(1).

## The Key Insight

The minimum only changes when you push something ≤ the current min, and only reverts when you pop that value. So keep a **second stack of minimums** that tracks the history of the min.

## Approach (your solution)

```python
class MinStack:

    def __init__(self):
        self.stack = []
        self.min = []

    def push(self, value: int) -> None:
        self.stack.append(value)
        if not self.min:
            self.min.append(value)
        else:
            if self.stack[-1] <= self.min[-1]:
                self.min.append(value)

    def pop(self) -> None:
        if self.stack[-1] == self.min[-1]:
            self.min.pop()
        self.stack.pop()

    def top(self) -> int:
        return self.stack[-1]

    def getMin(self) -> int:
        return self.min[-1]
```

- `self.stack` is the normal stack.
- `self.min` gets a value pushed only when it's ≤ the current min (the `<=` matters — it handles duplicate minimums).
- On `pop`, if the value leaving equals the current min, pop `self.min` too.
- `getMin()` is just `self.min[-1]`.

## Complexity

- **Time:** O(1) for every operation.
- **Space:** O(n) — the min stack holds at most `n` values.

## Pattern to Remember

**Auxiliary stack tracking state at each level.** Variant: store `(value, current_min)` pairs in a single stack.

## Edge Cases Handled

- Duplicate minimums (`push(0), push(0), pop()`) → `<=` ensures both are recorded, so the min stays `0` after one pop.

## What I Got Wrong / Things to Watch

_(fill in anything that tripped you up)_
