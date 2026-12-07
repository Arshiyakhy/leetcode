<!--
Title: Reverse Linked List
Difficulty: Easy
Topic: Linked List, Two Pointers
Link: https://leetcode.com/problems/reverse-linked-list/
-->
<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="206. Reverse Linked List · Easy · Linked List, Two Pointers · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/reverse-linked-list/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.py"><b>solution.py</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Given the `head` of a singly linked list, reverse the list and return the new head.

| Input | Output |
| :-- | :-- |
| `1 → 2 → 3 → 4 → 5 → None` | `5 → 4 → 3 → 2 → 1 → None` |

**Why this is harder than reversing an array:** a linked list has no random access. The only way forward is `.next`, and the moment you overwrite `curr.next`, you lose your only path to the rest of the list.

## The idea

> [!TIP]
> **Save the next node before you overwrite the pointer.**
> Walk two pointers, `prev` and `curr`, forward together. At each node: save `temp = curr.next`, flip `curr.next` to point back at `prev`, then slide both pointers forward.

Think of flipping dominoes as you walk past them, without losing sight of the next one in line.

## See it work

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/walkthrough-dark.svg">
  <img alt="Step-by-step: prev, curr and temp walk along 1 → 2 → 3, flipping one arrow per step" src="assets/walkthrough-light.svg" width="100%">
</picture>

The vermilion arrow in each row is the one that was just flipped. Notice the gap between `prev` and `curr`: that link is broken, which is exactly why `temp` has to be saved first.

## The algorithm

1. Start with `prev = None` (the new tail will point here) and `curr = head`.
2. While `curr` is not `None`:
   1. **Save:** `temp = curr.next`
   2. **Flip:** `curr.next = prev`
   3. **Slide prev:** `prev = curr`
   4. **Slide curr:** `curr = temp`
3. Return `prev`. It sits on the old tail, which is the new head.

## The code

```python
class Solution:
    def reverseList(self, head):
        prev, curr = None, head
        while curr:
            temp = curr.next     # 1. save the rest of the list
            curr.next = prev     # 2. flip the arrow backward
            prev = curr          # 3. slide prev forward
            curr = temp          # 4. slide curr forward
        return prev              # old tail = new head
```

## Also in C

```c
/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* reverseList(struct ListNode* head) {
    struct ListNode *p=NULL;
    struct ListNode *c=head;
    struct ListNode *n=NULL;
    if(c==NULL)return NULL;
    while(c!=NULL){
        n=c->next;
        c->next=p;
        p=c;
        c=n;

    }
    return p;
}
```

- Same three-pointer loop: `p` (previous), `c` (current), `n` (next). The early `NULL` check isn't needed; the loop already handles an empty list.

Accepted on LeetCode in 0 ms.

## Complexity

| Approach | Time | Space | Note |
| :-- | :--: | :--: | :-- |
| **Iterative, prev/curr** | **O(n)** | **O(1)** | three pointers, whatever the length |
| Recursive | O(n) | O(n) | one stack frame per node, can overflow on long lists |

<details>
<summary><b>Trace table for <code>1 → 2 → 3 → None</code></b></summary>

| step | temp (saved) | flip | prev | curr |
| :-: | :-: | :-- | :-: | :-: |
| start | — | — | None | 1 |
| 1 | 2 | `1.next = None` | 1 | 2 |
| 2 | 3 | `2.next = 1` | 2 | 3 |
| 3 | None | `3.next = 2` | 3 | None |

`curr` is `None`, so the loop ends and returns `prev = 3`: `3 → 2 → 1 → None` ✓

</details>

## Pattern to remember

> [!IMPORTANT]
> **Reversing pointers → `prev` and `curr` walk together, with `temp` saving the link you're about to destroy.**
> Before overwriting any `.next`, ask: "Do I still need the old value?" If yes, save it first.

The same save → flip → advance move powers:

- **Reverse Linked List II**: reverse only positions `left` to `right`
- **Swap Nodes in Pairs**: reverse two at a time
- **Reverse Nodes in k-Group**: reverse in chunks of `k`
- **Reorder List**: reverse the second half, then weave

## Edge cases

- **Empty list** (`head = None`): the loop never runs, and `prev = None` is returned.
- **One node** (`[5]`): the loop runs once, `5.next` stays `None`, and the same node is returned.
- **Two nodes** (`[1, 2]`): same steps as above, covered by the test in `solution.py`.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._ The classic bug is assigning `curr.next = prev` before saving `temp`, which drops the rest of the list. Write down what happened to you here.
