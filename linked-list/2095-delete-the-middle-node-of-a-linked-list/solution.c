/*
 * 2095. Delete the Middle Node of a Linked List
 * https://leetcode.com/problems/delete-the-middle-node-of-a-linked-list/
 * Submitted in C on LeetCode.
 */

/**
 * Definition for singly-linked list.
 * struct ListNode {
 *     int val;
 *     struct ListNode *next;
 * };
 */
struct ListNode* deleteMiddle(struct ListNode* head) {
    if (head == NULL || head->next == NULL)
        return NULL; 
    struct ListNode *fast = head;
    struct ListNode *slow = head;
    struct ListNode *prev = head;
    while(fast!=NULL && fast->next != NULL){
        fast = fast->next->next;
        slow=slow->next;
    }
    while(prev->next != slow)
        prev = prev->next;
    prev->next = slow->next;
    free(slow);
    return head;
}
