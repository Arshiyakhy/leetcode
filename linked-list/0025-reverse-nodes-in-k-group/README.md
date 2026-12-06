<!--
Title: Reverse Nodes in k-Group
Difficulty: Hard
Topic: Linked List, Recursion
Link: https://leetcode.com/problems/reverse-nodes-in-k-group/
Time: O(n)
Space: O(n / k)
Pattern: Reverse a block, recurse on the rest
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="25. Reverse Nodes in k-Group · Hard · O(n) time, O(n / k) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/reverse-nodes-in-k-group/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Reverse the list `k` nodes at a time. A final group shorter than `k` stays as it is.

| Input | Output |
| :-- | :-- |
| `head = [1,2,3,4,5]`, `k = 2` | `[2,1,4,3,5]` |
| `head = [1,2,3,4,5]`, `k = 3` | `[3,2,1,4,5]` |

## The idea

> [!TIP]
> Check that k nodes exist, cut them off, reverse them, and attach the result of recursing on the rest to the old head (now the block's tail).

Each block is an independent Reverse Linked List once it's cut loose. After reversing, the old head is the block's last node, so `head->next` is where the rest of the processed list attaches.

## The code

```c
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* reverse(struct ListNode* head){
    struct ListNode* p = NULL;
    struct ListNode* c = head;
    struct ListNode* n = NULL;
    while (c != NULL) {
        n = c->next;
        c->next = p;
        p = c;
        c = n;
    }
    return p;
}
struct ListNode* reverseKGroup(struct ListNode* head, int k) {
    int i = 0;
    struct ListNode* d = head;
    while (i<k){
        if(d == NULL)
            return head;
        d = d->next;
        i += 1; 
    }
    struct ListNode* kth = head;
    for (int j = 0; j < k-1; j++) kth = kth->next;
    kth->next = NULL;
    struct ListNode* reversed = reverse(head);
    head->next = reverseKGroup(d,k);
    return reversed;
}
```

- The first loop moves `d` k steps; if it hits `NULL`, fewer than k nodes remain, so return `head` unchanged.
- `kth->next = NULL` cuts the block so `reverse` stops at its end.
- `head->next = reverseKGroup(d, k)` links the reversed block to the processed remainder.
- Recursion depth is n / k; an iterative version brings space to O(1).

## Complexity

- **Time:** O(n)
- **Space:** O(n / k)

## Pattern to remember

> [!IMPORTANT]
> **Divide the list into blocks and reuse a simple reversal.** Reverse Linked List II is the one-block version.

## Edge cases

- `k = 1` → unchanged.
- Length a multiple of `k` → every block reversed.
- Leftover shorter than `k` → kept in order.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
