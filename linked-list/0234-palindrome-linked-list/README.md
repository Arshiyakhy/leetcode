<!--
Title: Palindrome Linked List
Difficulty: Easy
Topic: Linked List, Two Pointers, Stack, Recursion
Link: https://leetcode.com/problems/palindrome-linked-list/
Time: O(n)
Space: O(1)
Pattern: Middle, reverse the second half, compare
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="234. Palindrome Linked List · Easy · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/palindrome-linked-list/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Return whether a singly linked list reads the same forwards and backwards. Follow-up: O(n) time, O(1) space.

| Input | Output |
| :-- | :-- |
| `head = [1,2,2,1]` | `true` |
| `head = [1,2]` | `false` |

## The idea

> [!TIP]
> Find the middle with slow and fast, reverse the second half in place, then walk both halves together comparing values.

A singly linked list can't be read backwards, but after reversing its second half you can read that half from the end inwards. Comparing it with the first half checks the palindrome using no extra memory.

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
    if(head==NULL)
        return NULL;
    struct ListNode *p=NULL;
    struct ListNode *c=head;
    struct ListNode *n=NULL;
    while(c!=NULL){
        n=c->next;
        c->next=p;
        p=c;
        c = n;
    }
    return p;
}
bool isPalindrome(struct ListNode* head) {
    struct ListNode *fast = head;
    struct ListNode *slow = head;
    struct ListNode *middle = head;
    while(fast!=NULL && fast->next !=NULL){
        fast = fast->next->next;
        slow = slow->next;
        middle = middle->next;
    }
    slow = reverse(slow);
    while(head!=middle){
        if(slow->val != head->val)
            return FALSE;
        head = head->next;
        slow = slow->next;
    }
    return TRUE;
}
```

- `middle` moves with `slow`, marking where the first half ends.
- `reverse(slow)` flips the second half (the same prev / curr / next flip as Reverse Linked List).
- The comparison runs until `head` reaches `middle`.
- The list is left modified; reverse it back if the caller needs it intact.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Middle + reverse + compare.** It combines three classic linked-list moves; Reorder List uses the same first two steps.

## Edge cases

- One node → `true`.
- Odd length: the middle node belongs to the second half and doesn't affect the result.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
