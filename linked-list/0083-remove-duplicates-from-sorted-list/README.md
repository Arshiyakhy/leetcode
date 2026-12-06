<!--
Title: Remove Duplicates from Sorted List
Difficulty: Easy
Topic: Linked List
Link: https://leetcode.com/problems/remove-duplicates-from-sorted-list/
Time: O(n)
Space: O(1)
Pattern: Skip equal neighbours in place
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="83. Remove Duplicates from Sorted List · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/remove-duplicates-from-sorted-list/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given the head of a sorted linked list, delete duplicates so each value appears once. Return the list.

| Input | Output |
| :-- | :-- |
| `head = [1, 1, 2, 3, 3]` | `[1, 2, 3]` |

## The idea

> [!TIP]
> Duplicates sit next to each other. If the next node has the same value, unlink it; otherwise step forward.

Only advance `current` when the next value is different. That way a run of three or more equal values is removed one link at a time without skipping any.

## The code

```python
class Solution(object):
    def deleteDuplicates(self, head):
        """
        :type head: Optional[ListNode]
        :rtype: Optional[ListNode]
        """
        current = head

        while current and current.next:
            if current.val == current.next.val:
                current.next = current.next.next
            else:
                current = current.next

        return head
```

- `current.next = current.next.next` unlinks one duplicate.
- `current` stays put after an unlink, so it checks the new neighbour too.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Sorted list → compare with the neighbour.** Don't advance after deleting.

## Edge cases

- Empty list → loop never runs.
- All values equal → one node remains.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
