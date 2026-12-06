<!--
Title: Remove Linked List Elements
Difficulty: Easy
Topic: Linked List, Recursion
Link: https://leetcode.com/problems/remove-linked-list-elements/
Time: O(n)
Space: O(1)
Pattern: Dummy head + prev pointer
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="203. Remove Linked List Elements · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/remove-linked-list-elements/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Remove every node whose value equals `val` and return the new head.

| Input | Output |
| :-- | :-- |
| `head = [1,2,6,3,4,5,6]`, `val = 6` | `[1,2,3,4,5]` |
| `head = [7,7,7,7]`, `val = 7` | `[]` |

## The idea

> [!TIP]
> A dummy node before the head means removing the head is no different from removing any other node.

`prev` is the last node that's staying. When `p` should go, link `prev` past it; otherwise move `prev` forward. Because `prev` only advances on a kept node, runs of matching values are removed correctly.

## The code

```c
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* removeElements(struct ListNode* head, int val) {
    struct ListNode dummy;
    dummy.next = head;
    struct ListNode* prev = &dummy;
    struct ListNode* p = head;

    while (p != NULL) {
        struct ListNode* next = p->next;  // save next BEFORE anything
        if (p->val == val) {
            prev->next = next;
            free(p);
            // prev stays — don't advance it
        } else {
            prev = prev->next;  // only advance prev if we kept the node
        }
        p = next;  // safe — we saved this before freeing
    }

    return dummy.next;
}
```

- Save `next` before `free(p)`. Reading `p->next` after freeing it is undefined behaviour.
- Return `dummy.next`, not `head`, since the head may have been removed.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Dummy head nodes** remove the "what if it's the first node" special case from list edits.

## Edge cases

- Every node removed → `NULL`.
- Empty list → `NULL`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
