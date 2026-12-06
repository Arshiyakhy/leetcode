<!--
Title: Linked List Cycle II
Difficulty: Medium
Topic: Hash Table, Linked List, Two Pointers, Floyd's Cycle Detection
Link: https://leetcode.com/problems/linked-list-cycle-ii/
Time: O(n)
Space: O(1)
Pattern: Floyd: meet, then reset one pointer
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="142. Linked List Cycle II · Medium · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/linked-list-cycle-ii/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return the node where the cycle begins, or `NULL` if there's no cycle. O(1) memory.

| Input | Output |
| :-- | :-- |
| `head = [3,2,0,-4]`, tail links to index 1 | node with value `2` |

## The idea

> [!TIP]
> After slow and fast meet, a pointer from the head and a pointer from the meeting point, both moving one step, meet at the cycle's start.

Say the distance to the cycle start is a and they meet b steps into the cycle of length c. Fast went twice as far: 2(a + b) = a + b + kc, so a = kc − b. Walking a steps from the meeting point therefore lands on the cycle's start, the same place a pointer from the head reaches after a steps.

## The code

```c
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode *detectCycle(struct ListNode *head) {
    struct ListNode *slow = head;
    struct ListNode *fast = head;
    while(fast != NULL && fast->next != NULL){
        fast = fast->next->next;
        slow = slow->next;
        if(slow==fast){
           struct ListNode *entry = head; 
           while(slow != entry){
                slow = slow->next;
                entry = entry->next;
           }
           return entry;
        }
    }
    return NULL;
}
```

- Phase 1 is the Linked List Cycle check.
- Phase 2: `entry` starts at `head` and moves in step with `slow`.
- A hash set of visited nodes also works, but uses O(n) memory.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Floyd's algorithm, phase two.** Memorise the "reset one pointer to the head" step; it also solves Find the Duplicate Number.

## Edge cases

- No cycle → fast reaches `NULL` → return `NULL`.
- Cycle at the head → `entry` and `slow` meet at the head.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
