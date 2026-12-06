<!--
Title: Reverse Linked List II
Difficulty: Medium
Topic: Linked List
Link: https://leetcode.com/problems/reverse-linked-list-ii/
Time: O(n)
Space: O(1)
Pattern: Cut out the range, reverse, reconnect
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="92. Reverse Linked List II · Medium · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/reverse-linked-list-ii/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Reverse the nodes from position `left` to position `right` (1-based) and return the list.

| Input | Output |
| :-- | :-- |
| `head = [1,2,3,4,5]`, `left = 2`, `right = 4` | `[1,4,3,2,5]` |

## The idea

> [!TIP]
> Find the node before the range and the node after it, reverse the range on its own, then plug it back in between them.

Reversing a section is plain list reversal with two loose ends. Keep `prev` (before the section) and `end` (after it); after reversing, `prev` points to the old last node and the old first node points to `end`.

## The code

```c
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* reverseBetween(struct ListNode* head, int left, int right) {
    struct ListNode dummy;
    dummy.next = head;

    int n = 1, m = 1;
    struct ListNode* prev = &dummy;
    struct ListNode* next = head;

    while (n < left) {       // move prev to node just before 'left'
        prev = prev->next;
        n++;
    }
    while (m < right) {      // move next to node at 'right'
        next = next->next;
        m++;
    }

    struct ListNode* start = prev->next;   // first node to reverse
    struct ListNode* end = next->next;     // node after last reversed

    // Reverse from start to next (inclusive)
    struct ListNode* p = NULL;             // p starts as NULL, not prev
    struct ListNode* c = start;
    struct ListNode* ne = NULL;

    while (c != end) {       // go until we've passed 'next'
        ne = c->next;
        c->next = p;
        p = c;
        c = ne;
    }

    // Reconnect
    prev->next = next;       // prev points to new head of reversed section
    start->next = end;       // old start (now tail) points to rest of list

    return dummy.next;
}
```

- The dummy node handles `left == 1`, where the head itself changes.
- `prev` stops at position `left - 1`; `next` stops at position `right`.
- The reversal runs from `start` until it reaches `end`.
- `prev->next = next` and `start->next = end` reconnect both sides.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Partial reversal: remember both boundary nodes first.** Reverse Nodes in k-Group repeats this for every block.

## Edge cases

- `left == right` → unchanged.
- `left == 1` → the dummy node makes the head swap work.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
