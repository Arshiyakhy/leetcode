<!--
Title: Min Stack
Difficulty: Medium
Topic: Stack, Design
Link: https://leetcode.com/problems/min-stack/
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="155. Min Stack · Medium · O(1) time, O(n) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/min-stack/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Design a stack supporting `push`, `pop`, `top`, and `getMin` — all in O(1).

## The idea

> [!TIP]
> Keep a second stack whose top is always the current minimum. Push onto it only when the new value is ≤ its top, pop together.

The minimum only changes when you push something ≤ the current min, and only reverts when you pop that value. So keep a **second stack of minimums** that tracks the history of the min.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step walkthrough of 155. Min Stack" src="assets/walkthrough-light.svg" width="100%">
</picture>

## The code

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

## Pattern to remember

> [!IMPORTANT]
> **Auxiliary stack tracking state at each level.** Variant: store `(value, current_min)` pairs in a single stack.

## Edge cases

- Duplicate minimums (`push(0), push(0), pop()`) → `<=` ensures both are recorded, so the min stays `0` after one pop.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
