/*
 * 25. Reverse Nodes in k-Group
 * https://leetcode.com/problems/reverse-nodes-in-k-group/
 * Submitted in C on LeetCode.
 */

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
