<!--
Title: Delete Node in a Linked List
Difficulty: Medium
Topic: Linked List
Link: https://leetcode.com/problems/delete-node-in-a-linked-list/
Time: O(1)
Space: O(1)
Pattern: Copy the next node, then skip it
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="237. Delete Node in a Linked List · Medium · O(1) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/delete-node-in-a-linked-list/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

You're given only the node to delete (never the tail), not the head. Delete it from the list.

| Input | Output |
| :-- | :-- |
| `head = [4,5,1,9]`, `node = 5` | `[4,1,9]` |

## The idea

> [!TIP]
> You can't reach the previous node, so make this node become its successor: copy the next value in, then unlink the next node.

Without the previous node, you can't unlink the current one. But you can overwrite it: after copying `next`'s value, the list reads correctly if you skip the old `next` node.

## The code

```c
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
void deleteNode(struct ListNode* node) {
    node->val = node->next->val;
    node->next = node->next->next;
}
```

- `node->val = node->next->val;` then `node->next = node->next->next;`.
- Only works because the node is guaranteed not to be the tail.
- In C the skipped node could also be `free`d.

## Complexity

- **Time:** O(1)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Overwrite instead of unlink** when you can't reach the predecessor.

## Edge cases

- The tail can't be deleted this way (the problem rules it out).

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
