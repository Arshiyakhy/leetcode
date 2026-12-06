/*
 * 203. Remove Linked List Elements
 * https://leetcode.com/problems/remove-linked-list-elements/
 * Submitted in C on LeetCode.
 */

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
