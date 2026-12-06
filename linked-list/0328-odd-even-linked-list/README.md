<!--
Title: Odd Even Linked List
Difficulty: Medium
Topic: Linked List
Link: https://leetcode.com/problems/odd-even-linked-list/
Time: O(n)
Space: O(1)
Pattern: Two dummy lists, then join
-->

<picture>
  <source media="(prefers-color-scheme: dark)" srcset="assets/banner-dark.svg">
  <img alt="328. Odd Even Linked List · Medium · O(n) time, O(1) space" src="assets/banner-light.svg" width="100%">
</picture>

<p align="center">
  <a href="https://leetcode.com/problems/odd-even-linked-list/"><b>Open on LeetCode ↗</b></a> &nbsp;·&nbsp;
  <a href="solution.c"><b>solution.c</b></a> &nbsp;·&nbsp;
  <a href="../../README.md"><b>All problems</b></a>
</p>

## The problem

Group all nodes at odd positions first, followed by the nodes at even positions (1-based), keeping the relative order inside each group. O(1) extra space.

| Input | Output |
| :-- | :-- |
| `head = [1,2,3,4,5]` | `[1,3,5,2,4]` |
| `head = [2,1,3,5,6,4,7]` | `[2,3,6,7,1,5,4]` |

## The idea

> [!TIP]
> Deal the nodes into two lists like cards, odd positions to one and even to the other, then attach the even list after the odd one.

Dummy heads (`oddDummy`, `evenDummy`) mean there's no special case for the first node of each list. Nodes are re-linked, not copied, so extra space stays O(1).

## The code

```c
struct ListNode* oddEvenList(struct ListNode* head) {
    struct ListNode oddDummy = {0, NULL};
    struct ListNode evenDummy = {0, NULL};
    struct ListNode *odd = &oddDummy;
    struct ListNode *even = &evenDummy;
    int index = 1;

    while (head != NULL) {
        if (index % 2 != 0) {
            odd->next = head;
            odd = odd->next;
        } else {
            even->next = head;
            even = even->next;
        }
        head = head->next;
        index++;
    }

    even->next = NULL;
    odd->next = evenDummy.next;
    return oddDummy.next;
}
```

- `index` tracks position, starting at 1.
- `even->next = NULL` ends the even list; without it the last node could still point into the odd list and form a cycle.
- `odd->next = evenDummy.next` joins the two halves.

## Complexity

- **Time:** O(n)
- **Space:** O(1)

## Pattern to remember

> [!IMPORTANT]
> **Dummy head nodes for building lists.** Split a list into several by appending to tails, then stitch them together.

## Edge cases

- Empty or one-node list → unchanged.

## My notes

> [!WARNING]
> **What tripped me up:** _not written yet._
