<!--
Title: Delete the Middle Node of a Linked List
Difficulty: Medium
Topic: Linked List, Two Pointers
Link: https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/
Time: O(n)
Space: O(1)
Pattern: Slow / fast to find the middle
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="2095. Delete the Middle Node of a Linked List · Medium · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Delete the middle node of a linked list (index `⌊n / 2⌋`, 0-based) and return the head.

| Input | Output |
| :-- | :-- |
| `head = [1,3,4,7,1,2,6]` | `[1,3,4,1,2,6]` |
| `head = [2,1]` | `[2]` |

## The idea

> [!TIP]
> When fast reaches the end, slow is at the middle. Then find the node before slow and link around it.

Fast moves two steps for every one step of slow, so slow is halfway when fast runs out. Deleting needs the node before the middle, which your code finds with a second walk from the head.

## The code

```c
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* deleteMiddle(struct ListNode* head) {
    if (head == NULL || head->next == NULL)
        return NULL; 
    struct ListNode *fast = head;
    struct ListNode *slow = head;
    struct ListNode *prev = head;
    while(fast!=NULL && fast->next != NULL){
        fast = fast->next->next;
        slow=slow->next;
    }
    while(prev->next != slow)
        prev = prev->next;
    prev->next = slow->next;
    free(slow);
    return head;
}
```

- One- or zero-node list → return `NULL`.
- `prev` walks from `head` until `prev->next == slow`, then `prev->next = slow->next` unlinks it.
- `free(slow)` releases the deleted node.
- One-pass variant: start `fast` at `head->next->next` so `slow` stops one node early, right before the middle.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Slow / fast pointers find the middle in one pass.** Offset the start of `fast` to stop one node before it.

## Edge cases

- One node → `NULL`.
- Two nodes → the second is the middle.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
