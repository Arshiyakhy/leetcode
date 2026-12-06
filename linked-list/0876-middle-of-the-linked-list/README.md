<!--
Title: Middle of the Linked List
Difficulty: Easy
Topic: Linked List, Two Pointers
Link: https://leetcode.com/problems/middle-of-the-linked-list/
Time: O(n)
Space: O(1)
Pattern: Slow / fast pointers
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="876. Middle of the Linked List · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/middle-of-the-linked-list/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return the middle node of a linked list. With two middles, return the second one.

| Input | Output |
| :-- | :-- |
| `head = [1,2,3,4,5]` | node `3` |
| `head = [1,2,3,4,5,6]` | node `4` |

## The idea

> [!TIP]
> Move fast two steps and slow one step. When fast can't move any more, slow is in the middle.

Fast covers twice the distance, so slow is always halfway through what fast has seen. The loop condition `fast && fast->next` makes slow land on the second middle for even lengths.

## The code

```c
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* middleNode(struct ListNode* head) {
    if(head==NULL)
        return NULL;
    struct ListNode* fast = head;
    struct ListNode* slow = head;
    while(fast != NULL && fast->next !=NULL){
        fast = fast->next->next;
        slow = slow->next;
    }
    return slow;

}
```

- `while (fast != NULL && fast->next != NULL)` stops safely at either end.
- No length counting, no second pass.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Tortoise and hare.** The same two pointers find the middle, detect cycles and find a cycle's start.

## Edge cases

- One node → itself.
- Even length → second middle.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
