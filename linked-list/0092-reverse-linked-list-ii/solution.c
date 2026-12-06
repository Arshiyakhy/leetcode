/*
 * 92. Reverse Linked List II
 * https://leetcode.com/problems/reverse-linked-list-ii/
 * Submitted in C on LeetCode.
 */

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
